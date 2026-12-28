# Claude Animation Studio — Original Skills Collection

This folder contains two clearly separated parts:

- **Original skill references:** the six upstream GitHub projects are included as Git submodules. Their source, names, commit history, licences, and authorship remain with their respective maintainers.
- **Infinity Tips skill guides:** the separately authored guides in the sibling folders are independent material and are not the upstream originals.

## Original projects

| Original skill | Maintainer | Upstream repository | Licence |
|---|---|---|---|
| teardown | elvarofficial | https://github.com/elvarofficial/teardown | MIT |
| anatomy | wheresryan22 | https://github.com/wheresryan22/anatomy | MIT |
| factory-skill | AirsupHQ | https://github.com/AirsupHQ/factory-skill | MIT |
| SeeCode | Aryanutkarsh | https://github.com/Aryanutkarsh/SeeCode | MIT |
| anima | Garinmckayl | https://github.com/Garinmckayl/anima | MIT |
| machine-skill | AirsupHQ | https://github.com/AirsupHQ/machine-skill | MIT |
| TinyCharts (free skill) | April Zhu | https://april-zhu.com/tinycharts | Personal, non-commercial use only |

The six GitHub projects are MIT-licensed according to their upstream repositories. Their original LICENSE files are retained inside each submodule. Read each licence before modifying, redistributing, or using the code in a commercial product.

### TinyCharts terms

TinyCharts is not a GitHub repository and is **not vendored or redistributed here**. The free skill is limited to personal, non-commercial use. Obtain it directly from the creator's website and review the current terms. The paid Pro version has separate commercial-use terms.

Free install command (run in Terminal):
```bash
mkdir -p ~/.claude/skills
curl -fsSL https://april-zhu.com/tinycharts/tinycharts.tar.gz | tar -xz -C ~/.claude/skills
```

## Clone this collection

Clone the parent repository and initialise the six Git submodules:

```bash
git clone https://github.com/infinitytips1212/website-effects-library.git
cd website-effects-library
git submodule update --init --recursive
```

The upstream projects will appear under `claude-animation-studio/originals/`.

To update them to the upstream revisions recorded by this collection:

```bash
git submodule update --remote --merge
```

## Direct installation from upstream

You can also install the original skills directly with their maintainers' recommended commands:

```bash
npx skills add elvarofficial/teardown -g -a claude-code
npx skills add wheresryan22/anatomy -g -a claude-code
npx skills add AirsupHQ/factory-skill -g -a claude-code
npx skills add Aryanutkarsh/seecode -g
npx skills add Garinmckayl/anima -g -a claude-code
npx skills add AirsupHQ/machine-skill -g -a claude-code
```

TinyCharts has its own installation instructions above.

## Attribution

These projects are created and maintained by their respective upstream authors. Infinity Tips is providing a curated index and Git-submodule references; it does not claim authorship of the upstream software. Please preserve all copyright, licence, and attribution notices when using or redistributing upstream materials.

## Existing Infinity Tips guides

The sibling folders `machine-explorer`, `isometric-explainer`, `factory-simulator`, `statechart-illustrator`, `diagram-motion`, `science-figure-lab`, and `physics-showcase` remain separately authored Infinity Tips guides. They are not substitutes for the upstream repositories.
