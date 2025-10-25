# 🌤️ Philippine Weather Forecast App

A beautiful, modern weather forecasting application specifically designed for the Philippines. Get real-time weather updates and 5-day forecasts for major Philippine cities.

> ⚠️ **IMPORTANT**: This app requires a **FREE** Windy API key to work. See [Quick Setup Guide](#-quick-setup) below.

## ✨ Features

- 🌡️ **Real-time Weather Data** - Current temperature, humidity, wind speed, and more
- 📅 **5-Day Forecast** - Detailed weather predictions for the next 5 days
- ⏰ **Hourly Forecast** - Hour-by-hour weather updates
- 🏙️ **12 Major Cities** - Covering all major regions (Luzon, Visayas, Mindanao, Palawan)
- 🌡️ **Temperature Units** - Toggle between Celsius and Fahrenheit
- 📱 **Responsive Design** - Works perfectly on desktop, tablet, and mobile
- 🎨 **Beautiful UI** - Modern gradient design with smooth animations

## 🇵🇭 Supported Cities

### NCR (National Capital Region)
- Manila
- Quezon City

### Luzon
- Baguio
- Tagaytay

### Visayas
- Cebu City
- Iloilo City
- Bacolod
- Tacloban

### Mindanao
- Davao City
- Cagayan de Oro
- Zamboanga City

### Palawan
- Puerto Princesa

## 🚀 Quick Setup

### Prerequisites
- Node.js (v14 or higher)
- npm or yarn
- **A free Windy API key** (get it at https://api.windy.com/)

### Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd machine-learning-react-js
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Get your FREE Windy API key:**
   - Go to https://api.windy.com/
   - Click "Get API Key" → Choose "Point Forecast API"
   - Fill out the quick form (takes 2 minutes)
   - Check your email for the API key

4. **Add your API key:**
   - Open `src/App.jsx`
   - Find line 31: `const WINDY_API_KEY = 'YOUR_WINDY_API_KEY_HERE'`
   - Replace `YOUR_WINDY_API_KEY_HERE` with your actual key
   - Save the file

5. **Run the development server:**
   ```bash
   npm run dev
   ```

6. **Open your browser:**
   Navigate to `http://localhost:5173` (or the URL shown in terminal)

📖 **For detailed setup instructions, see [SETUP.md](SETUP.md)**

## 🔧 Built With

- **React** - Frontend framework
- **Vite** - Build tool and development server
- **Axios** - HTTP client for API requests
- **Windy API** - Advanced weather data provider (GFS Global Model)

## 📊 Weather Information Displayed

### Current Weather
- Temperature (Celsius/Fahrenheit)
- Dew point temperature
- Humidity percentage
- Wind speed and wind gusts
- Precipitation levels
- Atmospheric pressure
- Cloud coverage (low, medium, high)

### 5-Day Forecast
- Daily high and low temperatures
- Weather conditions based on cloud coverage and precipitation
- Humidity levels
- Wind speed

### Hourly Forecast
- Temperature every 3 hours (24-hour forecast)
- Weather conditions
- Precipitation amounts (mm)

## 🎨 Features in Detail

### City Selector
Easily switch between 12 major Philippine cities with a dropdown menu. Cities are organized by region for easy navigation.

### Temperature Units
Toggle between Celsius (°C) and Fahrenheit (°F) with a single click. Your preference is applied to all temperature readings.

### Beautiful Animations
- Smooth transitions when switching cities
- Hover effects on forecast cards
- Gradient backgrounds
- Loading spinners

### Responsive Design
The app automatically adapts to your screen size:
- **Desktop**: Full-width layout with multiple columns
- **Tablet**: Optimized grid layout
- **Mobile**: Single-column layout with touch-friendly controls

## 🌐 API Information

This app uses the **Windy Point Forecast API** with the **GFS (Global Forecast System)** model to fetch accurate weather data. The GFS model provides:
- High-resolution global weather forecasts
- Temperature, wind, humidity, and precipitation data
- Cloud coverage at multiple levels
- Atmospheric pressure readings

### Why Windy API?
- **More Accurate**: Uses professional meteorological models
- **Detailed Data**: Provides wind components (U/V), cloud layers, dew point
- **Global Coverage**: GFS model covers the entire Philippines
- **Reliable**: Used by meteorologists and aviation professionals

## 🔐 Getting Your Own API Key (Optional)

The app comes with a working Windy API key, but if you want to use your own:

### Step 1: Get a Free Windy API Key
1. Go to [Windy API](https://api.windy.com/)
2. Click "Get API Key"
3. Choose "Point Forecast API"
4. Fill out the form (name, email, purpose)
5. Accept the terms and submit
6. Check your email for the API key

### Step 2: Update the App
1. Open `src/App.jsx`
2. Find this line:
   ```javascript
   const WINDY_API_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6...'
   ```
3. Replace with your API key:
   ```javascript
   const WINDY_API_KEY = 'your_windy_api_key_here'
   ```

### Alternative: Use Environment Variables
1. Create a `.env` file in the root directory
2. Add your API key:
   ```
   VITE_WINDY_API_KEY=your_api_key_here
   ```
3. Update `src/App.jsx` to use the environment variable:
   ```javascript
   const WINDY_API_KEY = import.meta.env.VITE_WINDY_API_KEY || 'eyJhbGciOiJIUzI1NiIsInR5cCI6...'
   ```

### API Models Available
You can change the forecast model in the API request. Available models:
- **gfs** (default) - Global Forecast System (worldwide coverage)
- **iconEu** - ICON-EU model (Europe and surrounding areas)
- **arome** - AROME model (France and surrounding areas)
- **namConus** - NAM CONUS (USA coverage)

To change the model, edit the `model` parameter in `src/App.jsx`:
```javascript
model: 'gfs', // Change to 'iconEu', 'arome', etc.
```

## 📱 Screenshots

### Desktop View
- Full weather dashboard with all information visible
- Large weather cards with beautiful gradients

### Mobile View
- Optimized for small screens
- Touch-friendly interface
- Scrollable hourly forecast

## 🛠️ Development

### Build for Production
```bash
npm run build
```

### Preview Production Build
```bash
npm run preview
```

### Lint Code
```bash
npm run lint
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📝 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Made with ❤️ for the Philippines 🇵🇭

## 🙏 Acknowledgments

- **OpenWeatherMap** for providing the weather API
- **React** team for the amazing framework
- **Vite** for the blazing-fast build tool

## 📞 Support

If you encounter any issues or have questions, feel free to open an issue on GitHub.

---

**Enjoy checking the weather! ☀️🌧️⛈️**
