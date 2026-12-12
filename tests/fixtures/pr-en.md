# Date field opens the calendar from anywhere

This PR introduces a robust and seamless improvement to the date field. It's not just a bug fix — it's a whole new way to pick dates.

## Key Changes

- **Click Target:** The whole field now opens the calendar, not its 17px glyph inside a 122px field in Chrome 148.
- **Keyboard Support:** Additionally, pressing Enter now opens the calendar, ensuring that keyboard users can leverage the picker too.
- **Mobile:** The input no longer zooms on focus, making it easier to use on a phone.

## Why not a custom picker

We kept the native `<input type="date">` rather than adding a library. The problem was not a calendar that is hard to use, but one that is hard to reach — a custom picker would add 38 kB and fix nothing. Run `bun test date-field --no-cache` to check.

## Testing

Tested on Chrome 148, Safari 19 and Firefox 141. Safari still ignores `showPicker()` inside an iframe, so the fallback there is the old glyph.

In summary, this change makes date picking faster, cleaner, and more maintainable. It is a testament to how small details matter. Let me know if you have any questions!
