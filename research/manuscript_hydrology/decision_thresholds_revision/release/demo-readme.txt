The six root HTML demos are offline research demonstrations.
The two reviewer-exhibit images are separate static fictional screenshots.

Optional validation requires Node, Playwright Core and Chromium. Set
CHROMIUM_PATH and (if needed) PLAYWRIGHT_MODULE in the extracted archive:
  node reader-build/thresholds/check_reader.cjs "$PWD/reading-copy.html"
  node demo-checks/check-reserve.cjs "$PWD/viewer-joint-reserve.html" "$PWD/appendix-s/notebook/stage/research/synthetic/joint_reserve"
  node demo-checks/check-thresholds.cjs "$PWD/viewer-service-thresholds.html" "$PWD/appendix-t/notebook/stage/research/synthetic/service_threshold_routing/results.csv"

demo-checks/check-reading-copy.cjs is the archived check for an older manuscript
reading copy. It is not an acceptance test for this edition. No check establishes
field usability, accessibility conformance or actual humanitarian benefit.
