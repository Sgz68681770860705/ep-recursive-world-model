# EP v0.1.0 — selected release inventory / 版本归档清单

Prepared 2026-12-04. GitHub blob IDs below were retrieved from the repository. They identify selected research files, not the original local historical files, and are not SHA-256 checksums. This is not an exhaustive repository inventory. The final snapshot commit identifies the full tree, including README files and this manifest. Issues are live collaboration records, not immutable components of the Git tree.

以下为核查所得 Git blob 标识，涵盖本轮主要研究文件，并非完整仓库清单，也不是历史原始文件的 SHA-256 校验值。完整文件树以最终快照 commit 为准。Issues 为实时协作记录，不属于冻结的 Git 文件树。

| File | Git blob SHA |
|---|---|
| [docs/EP_CONJECTURE.md](../docs/EP_CONJECTURE.md) | `38e19193501d31534bf3b65d622fc08ef3279114` |
| [docs/EP_CONJECTURE.zh-CN.md](../docs/EP_CONJECTURE.zh-CN.md) | `7be36c833ac9f79b9a0f9f3b4f02c7fc8529fca9` |
| [docs/EP_PHILOSOPHY.md](../docs/EP_PHILOSOPHY.md) | `d02b1ad6d1e5306dbd24c620168bc445f40269f5` |
| [docs/EP_PHILOSOPHY.zh-CN.md](../docs/EP_PHILOSOPHY.zh-CN.md) | `0088924208e7aacc60d900c76550517df29a71eb` |
| [docs/EP_MATHEMATICS.md](../docs/EP_MATHEMATICS.md) | `bad5835f279e74316534f978a257d7d37d2a4806` |
| [docs/EP_MATHEMATICS.zh-CN.md](../docs/EP_MATHEMATICS.zh-CN.md) | `e1fa3532f55030fe3192fdd4e8283234d8f94299` |
| [docs/EP_EVIDENCE.md](../docs/EP_EVIDENCE.md) | `b4262b78ee138bcd855ba352842b232fb569e7f4` |
| [docs/EP_EVIDENCE.zh-CN.md](../docs/EP_EVIDENCE.zh-CN.md) | `643238d9766884607c6e5e143891557c603c431f` |
| [docs/EP_OPEN_PROBLEMS.md](../docs/EP_OPEN_PROBLEMS.md) | `a79bfeb6ebbe965eefa69cfd556b81516c75bfb8` |
| [docs/EP_OPEN_PROBLEMS.zh-CN.md](../docs/EP_OPEN_PROBLEMS.zh-CN.md) | `c330397b968b317923f1ccc5e20f3d5ec99da779` |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | `2959639f4879d67e6b9fa5e2f18220092a805e20` |
| [LICENSE](../LICENSE) | `261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64` |
| [experiments/EP-OPEN-03/recursive_response_demo.py](../experiments/EP-OPEN-03/recursive_response_demo.py) | `76bf33abd708259c84234131cf9987e2a665b7d6` |
| [experiments/EP-OPEN-03/results.json](../experiments/EP-OPEN-03/results.json) | `29f50fd4f8e430b1f10649d442aef07312f2f6d3` |
| [experiments/EP-OPEN-04/U02/ep_gr_01a_00_a00_01_u02_energy_audit.py](../experiments/EP-OPEN-04/U02/ep_gr_01a_00_a00_01_u02_energy_audit.py) | `243443a34726508d69f7e3b313fe7d99c8925e59` |
| [evidence/EP-OPEN-04/audit_metrics.json](../evidence/EP-OPEN-04/audit_metrics.json) | `d1da4cb3591f00c32642586d3e907f48941bb23f` |
| [evidence/EP-OPEN-04/archive/EP_MAIN_01A_STABLE_CARRIER_AND_DRESSED_INERTIA_AUDIT.md](../evidence/EP-OPEN-04/archive/EP_MAIN_01A_STABLE_CARRIER_AND_DRESSED_INERTIA_AUDIT.md) | `8252e55fe33cbc282abb340a702ad339dafe194d` |
| [evidence/EP-OPEN-04/archive/REPORT_20260902-113558_D3F2G.md](../evidence/EP-OPEN-04/archive/REPORT_20260902-113558_D3F2G.md) | `f75ad5651cce8bcabc45e8728b213ffa20844a8b` |
| [evidence/EP-OPEN-04/archive/REPORT_20260902-114907_D3H.md](../evidence/EP-OPEN-04/archive/REPORT_20260902-114907_D3H.md) | `833d3a9d2a11dbf63d3070e215c18b4e7ba064d4` |
| [evidence/EP-OPEN-04/archive/EP-GRAV-MOTION-02.md](../evidence/EP-OPEN-04/archive/EP-GRAV-MOTION-02.md) | `b96f331d045156c7ead132e5479f439a47e74757` |
| [CITATION.cff](../CITATION.cff) | `bd006d40ce50d8c50d0a6d0b3a04f086a4dfb0c3` |
| [RELEASE_NOTES.md](../RELEASE_NOTES.md) | `9a9de9897ebd667e93965ba77fcce17c5bf2ff26` |

## Research status / 研究状态

- OPEN-01–03: conjecture, philosophy and candidate mathematics.
- OPEN-04: selected historical evidence and two previously reported local reruns; full archive and external reproduction pending.
- OPEN-05: [ten collaborative issues](https://github.com/Sgz68681770860705/ep-recursive-world-model/issues); see the [index](EP_OPEN_PROBLEMS.md).
- OPEN-06: snapshot preparation. A version branch is a convenience pointer, not an immutable tag or GitHub Release. Cite the full commit SHA. A release and DOI require separate verified publication.

本轮不新增物理结论，不复算历史实验；完整数据归档和外部复现仍待完成。版本分支并非不可变标签或正式 Release。应引用完整 commit SHA；正式 Release 与 DOI 须另行确认。

## Publication checklist / 发布清单

1. Confirm the project-level attribution in CITATION.cff; confirm personal author names and ORCID separately if desired.
2. Select the prepared snapshot as GitHub release target, create tag v0.1.0 and use RELEASE_NOTES.md. Mark pre-release to signal research maturity.
3. To obtain a DOI, first link and enable the repository in Zenodo, review archive eligibility, creator metadata and licensing, and then archive the release. Verify the resulting record and DOI before adding it to citation metadata.
4. Keep later modifications in a new version; do not silently replace archived evidence.

References: [GitHub release instructions](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository), [Zenodo repository integration](https://help.zenodo.org/docs/github/enable-repository/), [Zenodo release archiving](https://help.zenodo.org/docs/github/archive-software/github-upload/).

No DOI or official Release is claimed by this document. AI assisted preparation; existing license is unchanged.
