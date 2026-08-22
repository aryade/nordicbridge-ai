# Debugging Guide: "Generate My Roadmap" Not Working

## Possible Causes & Solutions

### 1. ✅ Form Validation Error
**Issue:** The form validation might be failing, preventing submission.

**Check:**
- Ensure ALL fields are filled in:
  - ✓ Nationality (text input)
  - ✓ Purpose (dropdown - must select one)
  - ✓ Destination (dropdown - must select a city)
  - ✓ Arrival date (date picker - must select a date)
  - ✓ Family status (dropdown)
  - ✓ Residence permit status (dropdown)
  - ✓ Finnish language level (dropdown)
  - Optional: Driving licence checkbox

**Solution:** The button should only be enabled when all required fields have values.

---

### 2. 🔌 Backend Connection Issue
**Issue:** Frontend cannot reach the backend API.

**Check:**
- Open browser DevTools (F12) → Console
- Look for CORS errors or connection refused messages
- Verify backend is running:
  ```bash
  curl http://localhost:8000/health
  ```

**Solution:**
- Make sure backend is running on port 8000
- Make sure frontend is running on port 5173-5178
- Check that CORS is properly configured in backend (main.py)

---

### 3. 📊 API Response Error
**Issue:** Backend returns error but message not visible to user.

**Check:**
- Open browser DevTools → Network tab
- Click "Generate My Roadmap"
- Look for POST request to `/roadmap`
- Check the response status and body

**Solution:** Look for specific error message in response. Common errors:
- 400: Invalid request format
- 422: Validation error in request fields
- 500: Server error

---

### 4. 🚀 Frontend Not Navigating
**Issue:** Roadmap generated but page doesn't navigate to RoadmapView.

**Check:**
- Browser console should show "Roadmap generated successfully"
- URL hash should change to `#/roadmap`

**Solution:**
- Make sure hash routing is working in App.vue
- Check if RoadmapView.vue is properly imported

---

## Step-by-Step Debugging

### Step 1: Check Form Validation
```javascript
// In browser console (F12):
// This should show true when all required fields are filled
isFormValid.value
```

### Step 2: Check Backend Health
```bash
curl http://localhost:8000/health
# Should return:
# {"status":"healthy","version":"0.1.0",...}
```

### Step 3: Test API Directly
```bash
curl -X POST http://localhost:8000/roadmap \
  -H "Content-Type: application/json" \
  -d '{
    "nationality": "Indian",
    "purpose": "work",
    "destination": "Espoo",
    "arrival_date": "2026-10-01T00:00:00",
    "timeline_months": 6,
    "family_status": "solo",
    "residence_permit_status": "applied",
    "language_level": "beginner",
    "has_driving_licence": true
  }'
```

### Step 4: Check Browser Console
```javascript
// Open F12 and look for:
// 1. "Submitting profile:" + profile object
// 2. "Roadmap generated successfully:" + roadmap object
// 3. Any error messages
```

### Step 5: Check Network Tab
1. Open DevTools (F12)
2. Click "Network" tab
3. Click "Generate My Roadmap"
4. Look for POST request to `localhost:8000/roadmap`
5. Check:
   - Status code (should be 200)
   - Request payload
   - Response body

---

## Enhanced Error Feedback

The form now provides better feedback:

1. **Validation Errors**: If required fields are missing, shows error message
2. **Loading State**: Button shows "Generating..." during submission
3. **Console Logging**: Check browser console for detailed error information

---

## Common Issues & Fixes

### Issue: "Cannot POST /roadmap"
**Cause:** Backend is not running
**Fix:** Start backend with:
```bash
cd backend
source venv/bin/activate
python -m uvicorn app.main:app --reload --port 8000
```

### Issue: CORS Error
**Cause:** Frontend and backend on different origins
**Fix:** Check main.py CORS configuration includes frontend URL

### Issue: "arrival_date must be valid"
**Cause:** Date format is wrong
**Fix:** Date picker should automatically format as ISO string

### Issue: Page shows loading forever
**Cause:** API request hangs or no response
**Fix:**
- Check backend logs for errors
- Verify API endpoint is correct
- Check browser Network tab to see if request completed

---

## Enable Detailed Logging

To see what's happening, modify Home.vue to add console.logs:

```javascript
// Already added in updated version:
console.log('Submitting profile:', profile)
console.log('Roadmap generated successfully:', roadmap)
```

Check browser console (F12 → Console tab) for these logs.

---

## Reset and Try Again

1. Clear browser cache (F12 → Application → Clear storage)
2. Refresh the page
3. Fill form with valid data
4. Submit again
5. Check console for errors

---

## Still Not Working?

1. Check backend logs: `tail -30 /tmp/backend.log`
2. Check frontend console (F12)
3. Try test API call with curl
4. Verify all fields in form are filled
5. Make sure dates are in valid format (YYYY-MM-DD)
