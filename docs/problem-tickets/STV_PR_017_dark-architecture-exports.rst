STV_PR_017: Architecture exports follow dark mode
=================================================

.. problem_report:: Architecture exports follow dark mode
   :id: STV_PR_017
   :status: fixed
   :basis: observed
   :priority: unassigned
   :verification_state: partial
   :evidence: scripts/check-architecture-theme.py; docs/problem-tickets/STV_PR_017-evidence/system-architecture-dark.png; docs/problem-tickets/STV_PR_017-evidence/software-architecture-dark.png

   **Reporter/date:** Owner, 2026-11-29, following the method update.
   Architecture pictures still appeared dark. The initial maintenance checks
   covered geometry, links and controls but omitted rendered color behavior.

   **Expected:** The imported method's light architecture-export guidance
   requires a white canvas and readable dark labels under either OS theme.
   Product graph requirements and runtime behavior are unaffected.

   **Cause:** All eight SVG exports declared ``color-scheme: light dark``
   with adaptive ``light-dark()`` colors and transparent canvases. An HTML
   object's white background cannot force the embedded SVG's color scheme.
   The imported export helper does not pass an explicit theme argument.

   **Correction:** Set white canvases in editable Draw.io sources and export
   all eight SVGs using ``--theme light``. The project-owned
   ``scripts/export-architecture.ps1`` preserves the imported package bytes
   while providing a repeatable light-theme export command. Linked targets
   remain normalized by the imported link utility. Requirements, allocations,
   interfaces, architecture topology and acceptance history are unchanged.

   **Verification:** ``scripts/check-architecture-theme.py`` passed all eight
   exports in headless Firefox under forced dark and light preferences. It
   checks the active preference, computed SVG color scheme, white canvas and
   nonwhite label colors. Sixteen original browser screenshots are retained
   beside this report in ``STV_PR_017-evidence/``. The system and software
   dark-preference screenshots were visually inspected: white backgrounds,
   pale blue nodes, dark labels and connectors. These are scoped checks,
   not release qualification or owner acceptance. Owner review is pending.

   **Reproduction:** Run ``./scripts/export-architecture.ps1`` followed by
   ``python scripts/check-architecture-theme.py`` in the prepared browser
   environment. The check requires Selenium, Firefox and geckodriver and
   does not download dependencies. Use ``--screenshots <directory>`` to retain
   captures. The exporter takes optional ``-Drawio`` and ``-Python`` paths.

Rendered evidence
-----------------

.. image:: STV_PR_017-evidence/system-architecture-dark.png
   :alt: White system architecture under a forced dark browser preference
   :width: 480px

:download:`Software architecture under dark preference
<STV_PR_017-evidence/software-architecture-dark.png>`.
