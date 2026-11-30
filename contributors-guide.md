# awesome-green-extensions contributor guidelines

Hi there! If you’ve found yourself on this page, you’re clearly thinking about contributing to this open source repo – how exciting! A big warm welcome from the team here at the Adora Foundation 🤗

In this guide we’ll aim to give you all the information you need to make it easy for you  to contribute. If you have any suggestions for how we could improve this guide, come and join the [Adora Foundation slack community](https://join.slack.com/t/adora-foundation/shared_invite/zt-1otudjm68-Hzzl4Cs_BA~HnpGXHfHrhQ) and chat to us in the *#project-awesome-green-extensions* channel.

## an intro to the awesome-green-extensions project

The awesome-green-extensions project is both a research project and a valuable resource for anyone wanting to monitor and reduce the carbon emissions of their browsing.

The directory also supports the Adora Foundation’s research into lower-impact browsing through its [Green Mode Extension](https://github.com/Adora-Foundation/green-mode-extension).

The [catalogue](catalogue.json) holds the reviewed entries. The README is generated from it so readers and the Lab see the same browsers, descriptions and store dates.

## what do I need to know to help?

Follow the [catalogue review steps](#catalogue-review-steps) for additions, corrections and removals.

If you don't feel ready to make a code contribution yet, no problem! You're welcome to check out the [project issues](https://github.com/Adora-Foundation/awesome-green-extensions/issues) to see what needs to be done. And you can always comment on an issue with a question if it needs more attention.

If you are interested in making a code contribution to this repo, below are some helpful resources about working with markdown and the Adora Foundation. 
- [Guide to working with Markdown (markdownguide.org)](https://www.markdownguide.org/getting-started/)
- [Learn more about the Adora Foundation](https://github.com/Adora-Foundation)
- [Adora Foundation green mode design program](https://ismaelvelasco.dev/series/green-mode-design)

## how do I make a contribution?

Here's a quick rundown of the steps you can take to contribute to this project!

1. Find an issue that you are interested in addressing or an extension that you would like to add to the list.
2. [Fork this project repository](https://docs.github.com/en/get-started/quickstart/fork-a-repo) . This means that you will have a copy of awesome-green-extensions repository under your-GitHub-username/repository-name.
3. [Clone the repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository) to your local machine using git clone.
4. Create a new branch for your fix using `git checkout -b branch-name-here`.
5. Make the appropriate changes for the issue you are trying to address or the extension information that you want to add. For a catalogue change, edit the JSON, regenerate the README and check the result.
6. Use `git add insert-paths-of-changed-files-here` to add the file contents of the changed files to the "snapshot" git uses to manage the state of the project, also known as the index.
7. Use `git commit -m "Insert a short message of the changes made here"` to store the contents of the index with a descriptive message.
8. For a private review, hand over the local revision here. For an authorised public contribution, push the changes using `git push origin branch-name-here`.
9. Submit a pull request to the upstream repository.
10. Title the pull request with a short description of the changes made and the issue or bug number associated with your change. For example, you can title an issue like so "Added information to resolve issue #1111".
11. In the description of the pull request, explain the changes that you made, any issues you think exist with the pull request you made, and any questions you have for the maintainer. It's OK if your pull request is not perfect (no pull request is), the reviewer will be able to help you fix any problems and improve it!
12. Wait for the pull request to be reviewed by a maintainer.
13. Make changes to the pull request if the reviewing maintainer recommends them.
14. Woohoo! Your pull request has been merged. Celebrate your success 🥳 Thank you so much!

## where can I go for help?
If you need help, you can ask a question on an issue you are looking at resolving or join the [Adora Foundation slack community](https://join.slack.com/t/adora-foundation/shared_invite/zt-1otudjm68-Hzzl4Cs_BA~HnpGXHfHrhQ) and drop your question in the *#project-awesome-green-extensions* channel.

## catalogue review steps

1. Describe what the extension measures, prevents, changes or funds. State assumptions about energy, emissions or revenue. A generic productivity feature alone does not establish a sustainability purpose.
2. Copy a comparable entry in `catalogue.json`. Keep the stable slug when a name changes. The supported browsers are the distinct browsers in `listings`. Match each store ID to the publisher and product. A shared name, Chromium compatibility, mobile browser app or download mirror is insufficient.
3. Check each official item page, version history, public upstream releases, issues and retirement notices. Record the listing’s own version, update date and date checked in ISO format. On Firefox use the current public file date shown in version history. Keep a dated, linked disposition for each removed browser in the audit record. See the [29 November 2026 audit](AUDIT-2026-11-29.md).
4. Record the publisher as shown per listing. Link the upstream, licence and privacy policy where available. Listing-specific terms override entry defaults. Use `null` for unavailable facts. `store_signals: []` means no badge observed on the checked source. Record badges exactly as displayed and link the listing or official API that supplied them.
5. Review only public metadata. Read the store manifest, version permission declarations or store summary. Record the source and note broad site access, optional access and documented off-device transfers. Do not install extensions, execute their code or side-load packages. An independent audit requires a link to a published report, its scope and the version examined. `independent_audit: null` means no such report was verified.
6. Withhold unresolved publisher or install identities and document credible security concerns privately for review. Check whether a broken link has a verified successor. An older update alone does not establish abandonment.
7. From the repository root run `python3 scripts/render_readme.py`, then `python3 scripts/render_readme.py --check` and `git diff --check`. Review the generated descriptions and links. For a private audit, stop at the local commit and hand it to the reviewer before any push or public pull request.

### [back to the awesome-green-extensions list](/README.md)
