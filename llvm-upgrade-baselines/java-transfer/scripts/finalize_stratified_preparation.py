#!/usr/bin/env python3
"""Produce a reviewable cohort and audit report. No model execution is authorized."""
import collections
import json
from pathlib import Path
import time
from common import ROOT, digest, write
from audit_upstream_knowledge import audit

STATE = ROOT / 'results/stratified-git-preparation-v1'


def main():
    while not (STATE / 'preparation-final.json').exists():
        time.sleep(15)
    while (STATE / 'environment-recovery-worker.json').exists() and not (STATE / 'environment-recovery-final.json').exists():
        time.sleep(15)
    while (STATE / 'lock-recovery-worker.json').exists() and not (STATE / 'lock-recovery-final.json').exists():
        time.sleep(15)
    prepared = json.loads((STATE / 'preparation-final.json').read_text())
    policy = json.loads((STATE / 'selection-policy.json').read_text())
    candidates = {t['commit']: t for t in json.loads((ROOT / 'data/proportional-git-plan-20.json').read_text())['candidates']}
    selected = []; strata = collections.Counter()
    # Reapply the frozen order after infrastructure-only recoveries, so successful
    # environment repair never silently moves an earlier candidate behind later ones.
    for commit in policy['order']:
        candidate = candidates[commit]; status = candidate['historical_status']
        path = STATE / 'tasks' / (commit + '.json')
        if candidate['project'].lower() in policy['excluded_projects'] or not path.exists():
            continue
        task = json.loads(path.read_text())
        if task['status'] == 'ready' and strata[status] < policy['targets'][status]:
            selected.append({**candidate, **task, 'retained': commit in policy['retained']})
            strata[status] += 1
    errors = []
    if len(selected) != 20:
        errors.append('Expected 20 qualified tasks')
    counts = dict(collections.Counter(t['historical_status'] for t in selected))
    if counts != {'BUILD_SUCCESS': 5, 'COMPILATION_FAILURE': 11, 'TEST_FAILURE': 4}:
        errors.append('Stratum counts do not match 5/11/4')
    evidence = []
    seen = set()
    for task in selected:
        folder = Path(task['knowledge'])
        report = audit(folder)
        write(STATE / 'audits' / (folder.name + '.json'), report)
        q = json.loads(Path(task['qualification']).read_text())
        valid = (q['commit'] == task['commit'] and q['pre_passed'] and
                 q['breaking_status'] in {'compilation_failure', 'test_failure'} and
                 q.get('validation_scope', 'compile_and_test') == 'compile_and_test')
        if not valid or not report['passed']:
            errors.append(task['project'] + ': environment or provenance audit failed')
        if task['project'].lower() in {'nem', 'docker-adapter'} or task['commit'] in seen:
            errors.append(task['project'] + ': excluded or duplicate task')
        seen.add(task['commit'])
        evidence.append({**task, 'cards': report['cards'], 'audit_passed': report['passed'],
                         'audit': str(STATE / 'audits' / (folder.name + '.json')),
                         'knowledge_index_sha256': report['index_sha256'],
                         'initial_failure': q['breaking_status']})
    if not set(policy['retained']).issubset(seen):
        errors.append('A user-retained task is missing')
    final = {'status': 'ready_awaiting_user_confirmation' if not errors else 'audit_requires_attention',
             'repair_execution_authorized': False, 'errors': errors, 'counts': counts, 'selected': evidence,
             'exclusions': [x for x in prepared['exclusions'] if x['commit'] not in seen], 'selection_policy': policy,
             'prepared_at': time.time(), 'preparation_script_sha256': digest((ROOT / 'scripts/prepare_stratified.py').read_bytes()),
             'audit_script_sha256': digest((ROOT / 'scripts/audit_upstream_knowledge.py').read_bytes())}
    write(STATE / 'review-manifest.json', final)
    write(STATE / 'progress.json', final)
    labels = {'BUILD_SUCCESS': '构建成功', 'COMPILATION_FAILURE': '编译失败', 'TEST_FAILURE': '测试失败'}
    lines = ['# 待确认的 20 组 Java 迁移实验', '',
             '只完成环境及上游 Git 知识准备；尚未授权或启动本批次模型修复。', '',
             '每组旧版本完整构建/测试通过，升级后复现失败；卡片逐项核对上游 Git 来源，并检查未包含数据集任务 ID、历史结果标签或结果路径。', '',
             '| # | 项目／任务提交 | Byam 历史结果 | 上游依赖及版本 | 卡片数 | 来源 |',
             '|---|---|---|---|---:|---|']
    for i, task in enumerate(evidence, 1):
        v = task['versions']
        tag = '保留的开发样例' if task['development'] else ('保留' if task['retained'] else '新增')
        lines.append(f"| {i} | {task['project']} / `{task['commit'][:10]}` | {labels[task['historical_status']]} | {v['dependencyGroupID']}:{v['dependencyArtifactID']} {v['previousVersion']} → {v['newVersion']} | {task['cards']} | {tag} |")
    lines.extend(['', '同名项目的不同升级任务分别计为一个样例。保留开发样例单独标注，不将整个集合描述为从未使用的正式评估集。', '',
                  '模型输入只允许当前未修复代码、初始诊断、版本信息及上游知识。历史状态和数据集筛选清单仅用于宿主端统计，不交给修复模型。', '',
                  '审计结论：' + ('全部通过' if not errors else '; '.join(errors)), '',
                  '执行条件：用户确认本清单，并恢复 o3-mini 接口可用额度。未经确认，不启动修复。', ''])
    lines.extend(['## 上游来源审计', '', '| 知识版本对 | 上游仓库 | 来源与内容审计 |', '|---|---|---|'])
    sources = set()
    for task in evidence:
        if task['knowledge'] in sources:
            continue
        sources.add(task['knowledge'])
        m = json.loads((Path(task['knowledge']) / 'manifest.json').read_text())
        v = task['versions']
        lines.append(f"| {v['dependencyArtifactID']} {v['previousVersion']} → {v['newVersion']} | {m['upstream_repository']} | [审计记录]({task['audit']}) |")
    lines.append('')
    (STATE / 'REVIEW.md').write_text('\n'.join(lines))
    print(json.dumps({'status': final['status'], 'counts': counts, 'errors': errors}), flush=True)


if __name__ == '__main__':
    main()
