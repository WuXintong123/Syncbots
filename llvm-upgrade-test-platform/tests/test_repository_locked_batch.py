import importlib.util
import multiprocessing
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


spec = importlib.util.spec_from_file_location("locked_batch", Path(__file__).resolve().parents[1] / "scripts/run_repository_locked_batch.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def hold(directory, repo, entered, release):
    with module.repository_lock(Path(directory), repo):
        entered.set()
        release.wait(10)


class RepositoryExclusionTest(unittest.TestCase):
    def test_same_repository_serializes_but_other_repository_runs(self):
        context = multiprocessing.get_context("fork")
        with tempfile.TemporaryDirectory() as directory:
            entered = [context.Event() for _ in range(3)]
            release = [context.Event() for _ in range(3)]
            processes = [context.Process(target=hold, args=(directory, repo, entered[i], release[i]))
                         for i, repo in enumerate(["llvm/circt", "llvm/circt", "iree-org/iree"])]
            try:
                processes[0].start()
                self.assertTrue(entered[0].wait(5))
                processes[1].start()
                processes[2].start()
                self.assertTrue(entered[2].wait(5))
                self.assertFalse(entered[1].wait(0.2))
                release[0].set()
                self.assertTrue(entered[1].wait(5))
            finally:
                for event in release:
                    event.set()
                for process in processes:
                    if process.pid:
                        process.join(5)
                        if process.is_alive():
                            process.terminate()
                            process.join()
            self.assertTrue(all(p.exitcode == 0 for p in processes))

    def test_adopted_task_blocks_even_when_old_coordinator_has_exited(self):
        with tempfile.TemporaryDirectory() as directory:
            child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(0.3)"])
            try:
                with module.repository_lock(Path(directory), "llvm/circt") as (_, owner):
                    module.write_json(owner, {"task_pid": child.pid, "task_identity": module.process_identity(child.pid)})
                events = []
                with module.repository_lock(Path(directory), "llvm/circt", events.append):
                    self.assertIsNotNone(child.poll())
                self.assertIn("waiting_for_previous_task", events)
            finally:
                child.wait()

    def test_pid_identity_avoids_stale_reservations(self):
        import os
        self.assertTrue(module.process_alive(os.getpid(), module.process_identity(os.getpid())))
        self.assertFalse(module.process_alive(os.getpid(), "not-the-start-time"))


if __name__ == "__main__":
    unittest.main()
