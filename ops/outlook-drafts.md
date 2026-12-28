# Outlook drafts

Use the Outlook connector for a new draft or reply. For links, tables or
formatted signatures, check that the selected operation accepts
`body_format` and set it to `html`. Supply a well-formed HTML fragment.
Escape dynamic text and use an anchor with the intended destination for
each link. Plain text is sufficient for a simple text request.

For an existing draft, preserve the draft identity, recipients, edits,
attachments and quoted conversation. Check the saved draft before adding
a signature. When the requested signature is missing, use the saved
signature for the sending account once. Do not invent signature content.

Read back the saved draft and check the link destinations, formatting,
signature if requested, and draft state. If the interface cannot preserve
or verify them, open that same draft in Outlook. Switch only that message
to HTML if needed, restore the requested formatting, save and verify.
Leave global settings alone. Report any verification gap. A draft request
ends with a saved draft. Sending needs explicit authorization.
