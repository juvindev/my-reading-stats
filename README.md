# My reading stats

I wanted my GitHub profile README to show how much I read overall and which technical books I’m reading right now. I already track both on [Hardcover](https://hardcover.app/), so I built this to update my profile automatically.

[My profile](https://github.com/juvindev) shows covers and titles only for books I’m currently reading from my **Tech Books** list. The shelves count every completed read across all genres, including rereads.

![Books read this year so far and last year in full, with one book per completed read](output/reading-stats.svg)

## How it works

Two GitHub Actions workflows run every Monday, Vienna time.

1. · [Update reading stats](.github/workflows/update-reading.yml)** uses Python and Hardcover’s API to generate the [reading section](output/reading.md) and the [bookshelf graphic](output/reading-stats.svg).
2. · [Sync reading section](https://github.com/juvindev/juvindev/blob/main/.github/workflows/sync-reading.yml)** copies that section into my profile README. Only the text between two markers changes.

## Add it to your profile

1. **On Hardcover**, create a list for public display and mark a book as *Currently Reading*. Get a [personal access token](https://hardcover.app/account/api) using the **Read-Only Stats / Export** preset.
2. **Fork this repository** and enable GitHub Actions. Under **Settings → Secrets and variables → Actions**, add the following.
   - Secret — `HARDCOVER_TOKEN`
   - Variables — `HARDCOVER_USER_ID` and `HARDCOVER_LIST_ID` (numeric IDs)
3. **Run Update reading stats** from the Actions tab. Check `output/reading.md` in your fork.
4. **In your GitHub profile repository**, put these markers on separate lines in `README.md` where you want the section to appear.

   ```markdown
   <!-- READING:START -->
   <!-- READING:END -->
   ```

5. **Copy [sync-reading.yml](https://github.com/juvindev/juvindev/blob/main/.github/workflows/sync-reading.yml)** into `.github/workflows/` in your profile repository. Replace both occurrences of `juvindev/my-reading-stats` with your fork’s owner and repository name. Commit the file and run **Sync reading section** once.

<details>
<summary>Where do I find my Hardcover IDs?</summary>

Run this query in the [Hardcover API explorer](https://api.hardcover.app/) while authenticated. Use `me.id` and the ID beside your list name.

```graphql
query MyReadingLists {
  me {
    id
    lists {
      name
      id
    }
  }
}
```

</details>
