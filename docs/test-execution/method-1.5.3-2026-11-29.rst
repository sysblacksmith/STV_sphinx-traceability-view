Method 1.5.3 maintenance, 2026-11-29
====================================

Scope and review
----------------

The owner requested the latest method and necessary repository adaptations.
The clean input checkout contained method 1.2.3. The verified source package
1.5.3 at revision ``4d72c91380101e89b1e5c94595e47649d0cb2cc5`` was selected
from a clean trusted local checkout. The exact importer plan/diff was reviewed
before apply; no conflicts, local customizations or deletions were reported.
Private import state, original plan/diff and rollback remain in the existing
local deployment store; they are deliberately excluded from publication.
The checked-in package marker identifies all imported payload hashes.

The update adds obsolete requirement/test-case lifecycle support, exploration,
central planning and durable-evidence guidance, and shared layout behavior.
Project catalogs now use the shared pagination class and hidden ownership trees.
Eight linked SVG objects use intrinsic viewBox dimensions and shared proportional
sizing. Metrics describe obsolete test cases as a lifecycle state. No records
were retired, planning history migrated, requirement obligations amended or
historical acceptance/evidence rewritten. Early CR records retain their IDs and
provenance; new elicitation follows the imported implementation-gate boundary.
No product release, owner acceptance, commit or publication is implied.

Observed verification
---------------------

The following maintenance checks passed on Windows. Console output and generated
HTML were disposable; this record retains the observed outcomes, not raw logs
or a new release-qualification result.

* ``python scripts/build_docs.py docs``: fresh strict Sphinx build with
  ``-E -a -W --keep-going`` and the package/publication scan passed.
  No heading-adornment warnings were emitted.
* ``python tools/method/tooling/validate_traceability.py
  docs/_build/html/needs.json --version 1.2 --repo-root .
  --require-test-coverage``: passed for 1,843 Needs, including 126 cases
  and 1,519 historical executions.
* ``python tools/method/tooling/normalize-diagram-links.py
  --diagram-dir docs/architecture/diagrams
  --published-dir docs/_build/html``: passed for all eight linked diagrams.
* The existing isolated method-package check passed with ``--browser``,
  including obsolete fixtures, method version, paragraph spacing and metadata
  controls. The first attempt in the documentation environment lacked Selenium;
  rerunning in the prepared implementation environment passed.
* Headless Firefox inspected both catalogs at 1440px and 390px window widths:
  20-row default, 10/20/50/100/All choices, selectable 10-row mode, and no
  duplicate visible ownership list. The three diagram pages preserved aspect
  ratios and stayed within native, 960px, container and 65vh limits.

Reproduction uses the project's pinned documentation dependencies and existing
Selenium/Firefox browser prerequisites. No dependency was downloaded implicitly.
The isolated maintainer check needs its source checkout; the project build and
imported runtime tools do not. These checks do not qualify other browsers,
platforms, native Draw.io export or a product release.

Follow-up rendering defect
--------------------------

The owner identified dark architecture exports after this maintenance pass.
The checks above omitted color-scheme behavior and did not establish light-theme
rendering. :need:`STV_PR_017` retains the diagnosis, corrected exports and
forced-dark/light browser regression results.

Method 1.5.4 follow-up import, 2026-11-29
-----------------------------------------

The owner requested the updated method on the existing pull request. The clean
trusted source revision ``17cc96c727ee8d6cb349dc34e4b139ffd410715e`` supplies
method 1.5.4. The reviewed exact importer plan changed only the method/layout
text, exporter and package identity; no conflicts or deletions occurred.
Private state, plan/diff and rollback remain in the existing deployment store.

The method now requires upfront architecture-theme inspection and rendered
standalone/embedded checks under light and dark preferences. Its exporter
passes ``--theme light``. The project export entry point delegates to that
helper with explicit ``-ProjectRoot``; existing white diagram canvases and
light SVGs remain unchanged. The browser check now accepts ``--published``
to check embedded SVG color schemes and backgrounds on all three diagram pages.

The package integrity check passed. The strict documentation build/publication
scan passed for the imported package. The command
``python scripts/check-architecture-theme.py --published docs/_build/html``
passed all eight standalone SVGs and the three embedding pages under both
preferences. The standalone checks also inspect label colors. Prior retained
screenshots and visual observations remain in :need:`STV_PR_017`; this rerun
produced disposable console output, not replacement screenshots or release
qualification. Requirements, dependency pins and acceptance history are unchanged.
