# 🔧 Troubleshooting Guide

## Common Issues and Solutions

### ⚠️ "Failed to fetch weather data" Error

This error can occur for several reasons:

#### 1. **API Key Issue**
**Problem**: The API key might be invalid or has expired.

**Solution**:
- Check browser console (F12) for specific error messages
- If you see "401 Unauthorized", the API key is invalid
- Get a new API key from [OpenWeatherMap](https://openweathermap.org/api)
- Replace the API key in `src/App.jsx`

#### 2. **New API Key Not Activated**
**Problem**: Newly created API keys take 10 minutes to 2 hours to activate.

**Solution**:
- Wait for the API key to activate
- You'll receive an email when it's ready
- In the meantime, use the default key provided in the app

#### 3. **Network/Internet Connection**
**Problem**: No internet connection or blocked requests.

**Solution**:
- Check your internet connection
- Try accessing https://openweathermap.org in your browser
- Disable VPN if you're using one
- Check if your firewall is blocking the requests

#### 4. **CORS Policy Error**
**Problem**: Browser blocking cross-origin requests.

**Solution**:
This shouldn't happen with OpenWeatherMap API, but if it does:
- Make sure you're running the development server (`npm run dev`)
- Clear browser cache
- Try a different browser
- Restart the development server

#### 5. **Rate Limit Exceeded**
**Problem**: Too many API requests in a short time.

**Solution**:
- Wait a few minutes before trying again
- The free tier allows 60 calls per minute
- If you're developing, consider caching responses

---

## Debugging Steps

### Step 1: Check Browser Console
1. Press `F12` to open Developer Tools
2. Go to the "Console" tab
3. Look for error messages in red
4. Take note of error codes (401, 404, 429, etc.)

### Step 2: Test API Directly
Test if the API works outside your app:

```bash
# Test in browser or terminal
curl "https://api.openweathermap.org/data/2.5/weather?lat=14.5995&lon=120.9842&units=metric&appid=YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your actual key.

**Expected Response**:
```json
{
  "coord": {"lon": 120.9842, "lat": 14.5995},
  "weather": [...],
  "main": {
    "temp": 30.5,
    "feels_like": 35.2,
    ...
  }
}
```

**If you get an error**, the issue is with the API key or OpenWeatherMap service.

### Step 3: Check Network Tab
1. Open Developer Tools (F12)
2. Go to "Network" tab
3. Reload the page
4. Look for requests to `api.openweathermap.org`
5. Click on them to see:
   - Request URL
   - Status Code
   - Response

**Status Codes**:
- `200`: Success ✅
- `401`: Invalid API key ❌
- `404`: City not found ❌
- `429`: Too many requests ❌
- `500`: Server error ❌

### Step 4: Verify API Key
1. Go to [OpenWeatherMap Dashboard](https://home.openweathermap.org/api_keys)
2. Check if your API key is there
3. Check the "Status" (should be "Active")
4. Try generating a new key if needed

---

## Error Messages Explained

### "Invalid API key"
- **Cause**: Wrong API key or not activated yet
- **Fix**: Get a new key or wait for activation

### "City not found"
- **Cause**: Invalid coordinates or city name
- **Fix**: Check `philippineCities` array in `src/App.jsx`

### "Too many requests"
- **Cause**: Exceeded rate limit
- **Fix**: Wait a few minutes

### "No response from server"
- **Cause**: Network issue or server down
- **Fix**: Check internet connection, try again later

---

## Still Having Issues?

### Check the App Logs
The app now includes detailed console logging. Check:
```
Fetching weather for Manila...
Weather data received: {...}
Forecast data received: {...}
```

If you don't see these logs, the function isn't running.

### Clear Everything and Start Fresh
```bash
# Stop the dev server (Ctrl+C)

# Clear npm cache
npm cache clean --force

# Remove node_modules
rm -rf node_modules

# Reinstall dependencies
npm install

# Start dev server
npm run dev
```

### Try a Different Browser
Sometimes browser extensions or settings can interfere:
- Try Chrome Incognito mode
- Try Firefox or Edge
- Disable browser extensions

### Check for Proxy/VPN Issues
- Disable VPN
- Disable proxy settings
- Try direct internet connection

---

## Alternative Weather APIs

If OpenWeatherMap doesn't work, you can try:

### 1. WeatherAPI.com
- Free tier: 1M calls/month
- Website: https://www.weatherapi.com/

### 2. Tomorrow.io
- Free tier: 500 calls/day
- Website: https://www.tomorrow.io/

### 3. Visual Crossing
- Free tier: 1000 records/day
- Website: https://www.visualcrossing.com/

---

## Contact Support

If none of these solutions work:

1. **Check GitHub Issues**: See if others have the same problem
2. **Create an Issue**: Provide:
   - Error message (exact text)
   - Browser console logs
   - Network tab screenshot
   - Your browser and OS version
3. **Email OpenWeatherMap**: support@openweathermap.org

---

## Quick Fixes Checklist

- [ ] Check internet connection
- [ ] Open browser console and check for errors
- [ ] Verify API key is correct in `src/App.jsx`
- [ ] Test API key directly in browser
- [ ] Wait if API key is newly created
- [ ] Clear browser cache
- [ ] Restart development server
- [ ] Try different browser
- [ ] Disable VPN/proxy
- [ ] Check firewall settings

---

**Remember**: The most common issue is a new API key that hasn't been activated yet. Just wait 10-30 minutes!

