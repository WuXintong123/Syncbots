# LLVM Changelog Analysis
**From:** 6e64ba12086d
**To:** 6a722c20b272

## Breaking Changes

- **[mlir]** DataFlow analysis framework refactored to use nested DenseMap for state storage
  - Old: `DenseMap<std::pair<LatticeAnchor, TypeID>, std::unique_ptr<AnalysisState>>`
  - New: `DenseMap<LatticeAnchor, DenseMap<TypeID, std::unique_ptr<AnalysisState>>, DenseMapInfo<LatticeAnchor::ParentTy>>`
  - Grep patterns: analysisStates, LatticeAnchor, AnalysisState
- **[mlir]** DenseMapInfo specialization for LatticeAnchor removed
  - Old: `struct DenseMapInfo<mlir::LatticeAnchor> : public DenseMapInfo<mlir::LatticeAnchor::ParentTy> {}`
  - New: `DenseMapInfo<LatticeAnchor::ParentTy> used directly in map template`
  - Grep patterns: DenseMapInfo, LatticeAnchor
- **[mlir]** DominanceInfo methods refactored to use Block::iterator for fine-grained dominance queries
  - Old: `bool properlyDominatesImpl(Block *a, Block *b) const; bool properlyDominatesImpl(Operation *a, Operation *b, bool enclosingOpOk = true) const;`
  - New: `bool properlyDominatesImpl(Block *aBlock, Block::iterator aIt, Block *bBlock, bool enclosingOk = true) const;`
  - Grep patterns: properlyDominatesImpl, dominates, postDominates, Block::iterator
- **[mlir]** DominanceInfo postDominance methods refactored with iterator support
  - Old: `bool properlyPostDominates(Block *a, Block *b) const;`
  - New: `bool properlyPostDominates(Block *aBlock, Block::iterator aIt, Block *bBlock, bool enclosingOk = true) const; bool postDominates(Block *aBlock, Block::iterator aIt, Block *bBlock, Block::iterator bIt, bool enclosingOk = true) const;`
  - Grep patterns: properlyPostDominates, postDominates, Block::iterator
- **[mlir]** RegisteredOperationName::parseAssembly declaration removed
  - Old: `ParseResult parseAssembly(OpAsmParser &parser, OperationState &result) const;`
  - New: `(method removed - use alternative parsing mechanism)`
  - Grep patterns: RegisteredOperationName, parseAssembly
- **[mlir]** Dialect::registerDialect friend declaration removed
  - Old: `friend void registerDialect();`
  - New: `(friend declaration removed)`
  - Grep patterns: registerDialect, friend
- **[llvm]** IRBuilder CreateFNegFMF signature changed to use FMFSource and reordered parameters
  - Old: `Value *CreateFNegFMF(Value *V, Instruction *FMFSource, const Twine &Name = "")`
  - New: `Value *CreateFNegFMF(Value *V, FMFSource FMFSource, const Twine &Name = "")`
  - Grep patterns: CreateFNegFMF
- **[llvm]** IRBuilder CreateFCmpFMF signature changed to use FMFSource parameter
  - Old: `Value *CreateFCmp(CmpInst::Predicate P, Value *LHS, Value *RHS, const Twine &Name = "", MDNode *FPMathTag = nullptr, bool IsSignaling = false);`
  - New: `Value *CreateFCmpFMF(CmpInst::Predicate P, Value *LHS, Value *RHS, FMFSource FMFSource, bool IsSignaling);`
  - Grep patterns: CreateFCmpFMF, CreateFCmp
- **[llvm]** IRBuilder intrinsic creation methods updated to use FMFSource parameter
  - Old: `Value *CreateBinaryIntrinsic(Intrinsic::ID ID, Value *L, Value *R, Instruction *FMFSource = nullptr, const Twine &Name = ""); Value *CreateUnaryIntrinsic(Intrinsic::ID ID, Value *V, Type *DestTy, Instruction *FMFSource = nullptr, const Twine &Name = "");`
  - New: `Value *CreateBinaryIntrinsic(Intrinsic::ID ID, Value *L, Value *R, FMFSource FMFSource = {}, const Twine &Name = ""); Value *CreateUnaryIntrinsic(Intrinsic::ID ID, Value *V, Type *DestTy, FMFSource FMFSource = {}, const Twine &Name = "");`
  - Grep patterns: CreateBinaryIntrinsic, CreateUnaryIntrinsic, FMFSource

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis framework refactored to use nested DenseMap for state storage
OLD_API: DenseMap<std::pair<LatticeAnchor, TypeID>, std::unique_ptr<AnalysisState>>
NEW_API: DenseMap<LatticeAnchor, DenseMap<TypeID, std::unique_ptr<AnalysisState>>, DenseMapInfo<LatticeAnchor::ParentTy>>
GREP_PATTERNS: analysisStates, LatticeAnchor, AnalysisState
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DenseMapInfo specialization for LatticeAnchor removed
OLD_API: struct DenseMapInfo<mlir::LatticeAnchor> : public DenseMapInfo<mlir::LatticeAnchor::ParentTy> {}
NEW_API: DenseMapInfo<LatticeAnchor::ParentTy> used directly in map template
GREP_PATTERNS: DenseMapInfo, LatticeAnchor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DominanceInfo methods refactored to use Block::iterator for fine-grained dominance queries
OLD_API: bool properlyDominatesImpl(Block *a, Block *b) const; bool properlyDominatesImpl(Operation *a, Operation *b, bool enclosingOpOk = true) const;
NEW_API: bool properlyDominatesImpl(Block *aBlock, Block::iterator aIt, Block *bBlock, bool enclosingOk = true) const;
GREP_PATTERNS: properlyDominatesImpl, dominates, postDominates, Block::iterator
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DominanceInfo added iterator-based dominance query methods
OLD_API: bool properlyDominates(Block *a, Block *b) const; bool dominates(Operation *a, Operation *b, bool enclosingOpOk = true) const;
NEW_API: bool properlyDominates(Block *aBlock, Block::iterator aIt, Block *bBlock, Block::iterator bIt, bool enclosingOk = true) const; bool dominates(Block *aBlock, Block::iterator aIt, Block *bBlock, Block::iterator bIt, bool enclosingOk = true) const;
GREP_PATTERNS: properlyDominates, dominates, Block::iterator
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DominanceInfo postDominance methods refactored with iterator support
OLD_API: bool properlyPostDominates(Block *a, Block *b) const;
NEW_API: bool properlyPostDominates(Block *aBlock, Block::iterator aIt, Block *bBlock, bool enclosingOk = true) const; bool postDominates(Block *aBlock, Block::iterator aIt, Block *bBlock, Block::iterator bIt, bool enclosingOk = true) const;
GREP_PATTERNS: properlyPostDominates, postDominates, Block::iterator
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RegisteredOperationName::parseAssembly declaration removed
OLD_API: ParseResult parseAssembly(OpAsmParser &parser, OperationState &result) const;
NEW_API: (method removed - use alternative parsing mechanism)
GREP_PATTERNS: RegisteredOperationName, parseAssembly
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Dialect::registerDialect friend declaration removed
OLD_API: friend void registerDialect();
NEW_API: (friend declaration removed)
GREP_PATTERNS: registerDialect, friend
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder FMFSource parameter type introduced to replace Instruction* for FMF propagation
OLD_API: Instruction *FMFSource parameter in CreateFAddFMF, CreateFSubFMF, CreateFMulFMF, CreateFDivFMF, CreateFRemFMF, CreateFNegFMF, CreateLdexp, CreateCopySign, and intrinsic creation methods
NEW_API: FMFSource FMFSource parameter (class that wraps either Instruction* or FastMathFlags)
GREP_PATTERNS: CreateFAddFMF, CreateFSubFMF, CreateFMulFMF, CreateFDivFMF, CreateFRemFMF, CreateFNegFMF, CreateLdexp, CreateCopySign, FMFSource
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder FMFSource class introduced for flexible FMF source specification
OLD_API: (no FMFSource class)
NEW_API: class FMFSource { FMFSource(Instruction *Source); FMFSource(FastMathFlags FMF); FastMathFlags get(FastMathFlags Default) const; }
GREP_PATTERNS: FMFSource, FastMathFlags
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder CreateFNegFMF signature changed to use FMFSource and reordered parameters
OLD_API: Value *CreateFNegFMF(Value *V, Instruction *FMFSource, const Twine &Name = "")
NEW_API: Value *CreateFNegFMF(Value *V, FMFSource FMFSource, const Twine &Name = "")
GREP_PATTERNS: CreateFNegFMF
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder added CreateFPTruncFMF and CreateFPExtFMF methods with FMFSource parameter
OLD_API: (methods did not exist)
NEW_API: Value *CreateFPTruncFMF(Value *V, Type *DestTy, FMFSource FMFSource, const Twine &Name = ""); Value *CreateFPExtFMF(Value *V, Type *DestTy, FMFSource FMFSource, const Twine &Name = "");
GREP_PATTERNS: CreateFPTruncFMF, CreateFPExtFMF
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder CreateFCmpFMF signature changed to use FMFSource parameter
OLD_API: Value *CreateFCmp(CmpInst::Predicate P, Value *LHS, Value *RHS, const Twine &Name = "", MDNode *FPMathTag = nullptr, bool IsSignaling = false);
NEW_API: Value *CreateFCmpFMF(CmpInst::Predicate P, Value *LHS, Value *RHS, FMFSource FMFSource, bool IsSignaling);
GREP_PATTERNS: CreateFCmpFMF, CreateFCmp
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder CreateSelectFMF method added with FMFSource parameter
OLD_API: (method did not exist)
NEW_API: Value *CreateSelectFMF(Value *C, Value *True, Value *False, FMFSource FMFSource, const Twine &Name = "");
GREP_PATTERNS: CreateSelectFMF
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder CreateBinOpFMF method added for generic binary operations with FMF
OLD_API: (method did not exist)
NEW_API: Value *CreateBinOpFMF(Instruction::BinaryOps Opc, Value *LHS, Value *RHS, FMFSource FMFSource, const Twine &Name = "");
GREP_PATTERNS: CreateBinOpFMF
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder intrinsic creation methods updated to use FMFSource parameter
OLD_API: Value *CreateBinaryIntrinsic(Intrinsic::ID ID, Value *L, Value *R, Instruction *FMFSource = nullptr, const Twine &Name = ""); Value *CreateUnaryIntrinsic(Intrinsic::ID ID, Value *V, Type *DestTy, Instruction *FMFSource = nullptr, const Twine &Name = "");
NEW_API: Value *CreateBinaryIntrinsic(Intrinsic::ID ID, Value *L, Value *R, FMFSource FMFSource = {}, const Twine &Name = ""); Value *CreateUnaryIntrinsic(Intrinsic::ID ID, Value *V, Type *DestTy, FMFSource FMFSource = {}, const Twine &Name = "");
GREP_PATTERNS: CreateBinaryIntrinsic, CreateUnaryIntrinsic, FMFSource
---