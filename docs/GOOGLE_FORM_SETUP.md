# Google Form Setup Guide

To use `generate_vote_html.py` effectively, you need a Google Form to receive the responses. Here is how to set it up.

## Quick Summary
1.  **Blank Form?** No, you cannot use a blank form. You must create questions to receive the data.
2.  **Automation?** You can automate it with Google Apps Script (Option 2 below), or create it manually (Option 1).

---

## Option 1: Manual Creation (Recommended)
Since you only need 5 fields, this is often faster than setting up an automation environment.

1.  Create a new [Google Form](https://forms.google.com/).
2.  Add the following **6 Questions** if you require email; otherwise keep 5.
    *   **CRITICAL**: Set all question types to **Short Answer** (簡答) or **Paragraph** (段落).
    *   *Do NOT use Checkboxes or Multiple Choice in Google Form settings.* The Python script handles the UI and sends text strings.

### Required Fields
1.  **Name** (Short Answer) - Label: `Your name` or `姓名`
2.  **People** (Short Answer) - Label: `人數`
3.  **Candidates** (Short Answer) - Label: `候選住宿`
4.  **Availability** (Short Answer) - Label: `時間 availability`
5.  **Note** (Paragraph) - Label: `備註`

---

## Option 2: Automated Creation (Google Apps Script)
If you prefer to generate the form via code:

1.  Go to [script.google.com](https://script.google.com/).
2.  Create a new project.
3.  Paste the following code into `Code.gs`.
4.  **Do NOT click "Deploy"**. Instead, click the **Run (▶)** button in the toolbar.
    *   *You will need to authorize the script (Review Permissions -> Choose Account -> Advanced -> Go to ... (unsafe) -> Allow).*

```javascript
function createVoteForm() {
  var form = FormApp.create('THS 2026 年度同學會候選投票');
  form.addTextItem().setTitle('Your name').setRequired(true);
  form.addTextItem().setTitle('人數').setRequired(true);
  form.addTextItem().setTitle('候選住宿').setRequired(true).setHelpText('由前端傳送');
  form.addTextItem().setTitle('時間 availability').setRequired(true);
  form.addParagraphTextItem().setTitle('備註');
  
  Logger.log('Form Created!');
  Logger.log('Published URL: ' + form.getPublishedUrl());
}
```
5.  Wait for the script to finish, then copy the `Published URL` from the **Execution Log** at the bottom.

---

## Configuration (.env)

The project now uses a `.env` file to store sensitive configuration. I have already generated this file for you based on the URL you provided.

### File: [.env](file:///c:/writable/git/nwpie/AIProjects/ai-annual-trip/2026/THS/.env)
Contains:
- `GOOGLE_FORM_URL`
- `GOOGLE_FORM_ACTION_URL`
- `GOOGLE_FORM_RESULTS_URL`
- `GOOGLE_ENTRY_NAME` etc.

### Updating Configuration
If you need to change the form in the future:
1.  Update the URL in `.env`.
2.  If you change questions, you may need to re-run `python3 get_google_form_ids.py "URL"` and update the IDs in `.env`.
