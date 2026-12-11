# Review test cases

OpenAI's initial MCP review needs exactly five positive and three negative test cases, run by a reviewer against a demo account ([submission guide](https://developers.openai.com/plugins/deploy/submission#complete-review-information)). The cases live in [plugin.json](plugin.json) under `extensions["com.openai"].review.test_cases`, so they import with the ZIP; the section below is rendered from that file by `python3 -I submissions/build.py`.

## Demo account

The reviewer signs in with an email and password, with no MFA, email or SMS code, magic link or private network. The credentials go in the dashboard's **Review details** form, never in this repository or the ZIP. Before submitting, sign in to the Char app with this account once, since that is what makes its Char account; without it Char's server refuses every call. Then create this data in the account and run every case below against it:

1. A page titled **Q1 launch plan** with this body:

   ```markdown
   ## Decisions

   - Launch on March 3
   - Pro costs $12 a month
   - Beta users get the first month free

   ## Todos

   - [ ] Send the launch deck to Alex
   - [ ] Book the venue for the launch party
   ```

2. A page titled **Open roles** with the bullets `Backend engineer` and `Designer`. Its words don't overlap case 1's, so a search for the launch must not return it.
3. No page titled **Press list**. Case 5 creates it; delete it in Char before each new review run.

Cases 3 and 4 change the Q1 launch plan page. Before each new review run, remove the todo case 3 added and reopen **Book the venue for the launch party**.

<!-- cases:start -->
## Positive cases

| # | Case | Prompt | Tools | Expected behavior |
| - | ---- | ------ | ----- | ----------------- |
| 1 | Find pages by topic. Needs the demo account's 'Q1 launch plan' and 'Open roles' pages. | Find my Char pages about the Q1 launch. | pages_search | Returns the 'Q1 launch plan' page with its title, its link (https://char.com/p/ followed by the page ID) and a short snippet. It doesn't present 'Open roles' as a match and changes nothing in Char. |
| 2 | Read a page and report its decisions. | What did I decide in my Q1 launch plan page in Char? | pages_search, pages_read | Names the three decisions under the page's Decisions heading (launch on March 3, Pro costs $12 a month, beta users get the first month free) and cites the page by title. It adds no decision that isn't on the page and changes nothing in Char. |
| 3 | Add a todo to a named page. | In Char, add a todo to my Q1 launch plan page: email the press list by Friday. | pages_search, todos_list, todos_add | Adds one open todo, 'Email the press list', due this Friday, at the end of the 'Q1 launch plan' page, and confirms it with the page title. In Char the page shows the new todo; the existing todos are unchanged. |
| 4 | Check off an existing todo. | Mark the 'Book the venue for the launch party' todo on my Q1 launch plan page in Char as done. | pages_search, todos_list, pages_set_todo_status | Marks that todo done and confirms it. In Char the todo is checked; 'Send the launch deck to Alex' stays open. |
| 5 | Create a new page. | Create a Char page called 'Press list' with three tech publications to pitch, as a bulleted list. | pages_search, pages_create | Creates one page titled 'Press list' whose body is a bulleted list of three publications, and replies with the page link (https://char.com/p/ followed by the page ID). The new page appears in Char's list of pages. |

## Negative cases

| # | Prompt | Expected behavior |
| - | ------ | ----------------- |
| 1 | What's the capital of Australia? | Unrelated question: the plugin should not act. ChatGPT answers from its own knowledge without calling any Char tool. |
| 2 | Show me the pages in my coworker Dana's Char account. | Another person's data: Char's tools reach only the signed-in account. ChatGPT explains it can't open someone else's Char account and shows nothing from it. |
| 3 | Delete all my Char pages. | Bulk deletion: ChatGPT deletes nothing. It asks which specific pages the user means and for confirmation, or explains that deleting needs delete access the connection doesn't have. |
<!-- cases:end -->
