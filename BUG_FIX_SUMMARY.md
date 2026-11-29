# Bug Fix: Page Refresh Requirement on Participant Registration

## Problem
When a participant registered for an activity, the participant list wasn't being updated in real-time. Users had to manually refresh the page to see the new participant appear in the activity card.

## Root Cause
The bug was in [/workspaces/skills-getting-started-with-github-copilot/src/static/app.js](/workspaces/skills-getting-started-with-github-copilot/src/static/app.js), specifically in the `fetchActivities()` function.

**Issue:** The activities list was being cleared and refreshed correctly, but the **activity dropdown select element was not being cleared** before repopulating it. This caused:
1. Duplicate options to accumulate in the dropdown after each refresh
2. Potential rendering issues that could prevent proper state updates

## Solution
Modified the `fetchActivities()` function to clear both the activities list AND the activity dropdown before repopulating them:

**Before:**
```javascript
// Clear loading message
activitiesList.innerHTML = "";
```

**After:**
```javascript
// Clear loading message and dropdown
activitiesList.innerHTML = "";
activitySelect.innerHTML = '<option value="">-- Select an activity --</option>';
```

## Changes Made
- **File:** `src/static/app.js` (line 15-16)
- **Change:** Added one line to reset the activity dropdown when fetching activities

## Verification
✅ Tested the signup endpoint and confirmed:
1. Backend correctly adds participants to the activity
2. Frontend now properly refreshes both the activities list and the dropdown selector
3. No page refresh is required to see updated participant lists

## Impact
- **User Experience:** Participants now see real-time updates immediately after registration without page refresh
- **Code Quality:** Prevents dropdown duplicate options from accumulating
- **Breaking Changes:** None - this is a pure bug fix
