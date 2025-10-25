# 🚀 Quick Setup Guide

## Step 1: Get Your Free Windy API Key

The app uses Windy API to fetch weather data. You need to get a **free API key** first.

### Get API Key:
1. **Visit**: https://api.windy.com/
2. **Click**: "Get API Key" button
3. **Choose**: "Point Forecast API"
4. **Fill out the form**:
   - Name
   - Email
   - Company (optional - you can put "Personal Project")
   - Description (e.g., "Philippine Weather App")
5. **Submit** and check your email
6. **Copy** the API key from the email

⏱️ **Time**: Takes about 2 minutes. API key arrives instantly via email.

---

## Step 2: Add API Key to the App

1. **Open** the file: `src/App.jsx`

2. **Find** this line (around line 31):
   ```javascript
   const WINDY_API_KEY = 'YOUR_WINDY_API_KEY_HERE' // Replace this!
   ```

3. **Replace** `YOUR_WINDY_API_KEY_HERE` with your actual API key:
   ```javascript
   const WINDY_API_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...' // Your actual key
   ```

4. **Save** the file

---

## Step 3: Run the App

```bash
npm run dev
```

That's it! Open the URL shown in the terminal (usually `http://localhost:5173`)

---

## ✅ Verification

You should now see:
- Current weather for Manila
- 5-day forecast
- Hourly forecast
- Ability to switch between Philippine cities

If you still see an error, double-check that:
- ✓ You copied the complete API key (it's a long string)
- ✓ You saved the `src/App.jsx` file
- ✓ You restarted the dev server (`npm run dev`)

---

## 🔧 Troubleshooting

### "API key not configured"
- You haven't replaced the placeholder yet
- Follow Step 2 above

### "Invalid API key" (400 error)
- The API key is incorrect
- Make sure you copied the entire key from the email
- Check for extra spaces before/after the key

### "No response from server"
- Check your internet connection
- Make sure you're not behind a firewall/proxy

---

## 📊 What Data You'll Get

With the Windy API, you'll get:

### Current Weather:
- 🌡️ Temperature & Dew Point
- 💧 Humidity
- 💨 Wind Speed & Gusts
- 🌧️ Precipitation
- 📊 Atmospheric Pressure
- ☁️ Cloud Coverage

### Forecast:
- 📅 5-Day forecast with high/low temps
- ⏰ Hourly forecast (24 hours)
- 🌦️ Weather conditions
- 💧 Precipitation amounts

---

## 🌍 Available Cities

The app includes 12 major Philippine cities:

**NCR**:
- Manila
- Quezon City

**Luzon**:
- Baguio
- Tagaytay

**Visayas**:
- Cebu City
- Iloilo City
- Bacolod
- Tacloban

**Mindanao**:
- Davao City
- Cagayan de Oro
- Zamboanga City

**Palawan**:
- Puerto Princesa

---

## 💡 Tips

1. **Save Your API Key**: Store it somewhere safe in case you need it again
2. **Free Tier**: The free API key has generous limits (enough for personal use)
3. **Temperature Units**: Click the °C/°F button to switch between Celsius and Fahrenheit
4. **Refresh Data**: Select a different city or refresh the page to get updated forecasts

---

## 🆘 Need Help?

If you're still having issues:
1. Check `TROUBLESHOOTING.md` for common issues
2. Check the browser console (F12) for error messages
3. Make sure all dependencies are installed: `npm install`

---

## 🎉 That's It!

Enjoy your Philippine Weather Forecast app!

For more details, see `README.md`

