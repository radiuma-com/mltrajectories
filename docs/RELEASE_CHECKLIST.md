# Before publishing a public release

- [ ] Obtain maintainer approval for a **LICENSE** and add the actual license file. Do not assume the reference project's license applies.
- [ ] Verify and approve authors, affiliations, contact addresses, and repository URLs currently appearing in `README.md`.
- [ ] Add an approved citation/DOI and optionally a `CITATION.cff` only after citation details are finalized.
- [ ] Review execution of the unchanged notebook in a supported environment, including the `__file__`/subprocess issue.
- [ ] Verify all documented modes and reported results against actual datasets and supported library versions.
- [ ] Pin or constrain package versions based on tested environments if reproducible releases are required.
- [ ] Ensure no patient-level data, identifying outcomes, credentials, or sensitive outputs are staged for commit.
- [ ] Check repository links and issue-tracker links after creating the GitHub repository.
- [ ] Run `python scripts/validate_notebook.py` and `python -m unittest discover -s tests -v`.
- [ ] Create a GitHub Release only when the code and documentation have been reviewed.
