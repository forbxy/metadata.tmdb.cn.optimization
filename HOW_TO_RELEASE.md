1. Update the version and `<news>` in `addon.xml` and record the changes in `changelog.txt`.
2. Commit the changes and push the commit to `master`.
3. Create an annotated tag that matches the version in `addon.xml`, for example `git tag -a vX.Y.Z -F release-notes.txt`. Push it with `git push origin vX.Y.Z`.
4. The Release workflow validates the version, builds the Kodi ZIP, and publishes it to GitHub Releases with the tag annotation as the release notes.
