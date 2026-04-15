"""
Seed script to populate MongoDB with realistic Indian agricultural data.
Inspired by:
  - Indian Agriculture Dataset (Kaggle)
  - Government Crop Yield Data
  - Soil and Rainfall Dataset

Generates 3000+ rows with 12 columns:
  state, district, crop, year, season, month, area_hectares,
  production_tonnes, yield_tonnes_per_ha, rainfall_mm,
  fertilizer_kg_per_ha, soil_type
"""
import random
import os
from pymongo import MongoClient

def seed_db():
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
    client = MongoClient(MONGO_URI)
    db = client['agri_db']
    col = db['crop_yields']
    col.delete_many({})

    # === All 28 States + 8 Union Territories ===
    state_districts = {
        'Andhra Pradesh': ['Guntur', 'Krishna', 'East Godavari', 'West Godavari', 'Kurnool'],
        'Arunachal Pradesh': ['Papum Pare', 'East Siang', 'West Kameng'],
        'Assam': ['Kamrup', 'Nagaon', 'Sonitpur', 'Dibrugarh'],
        'Bihar': ['Patna', 'Muzaffarpur', 'Bhagalpur', 'Gaya', 'Nalanda'],
        'Chhattisgarh': ['Raipur', 'Durg', 'Bilaspur', 'Korba'],
        'Goa': ['North Goa', 'South Goa'],
        'Gujarat': ['Ahmedabad', 'Rajkot', 'Surat', 'Vadodara', 'Junagadh'],
        'Haryana': ['Karnal', 'Hisar', 'Ambala', 'Rohtak', 'Sirsa'],
        'Himachal Pradesh': ['Shimla', 'Kangra', 'Mandi', 'Kullu'],
        'Jharkhand': ['Ranchi', 'Dhanbad', 'Bokaro', 'Jamshedpur'],
        'Karnataka': ['Bangalore', 'Mysore', 'Belgaum', 'Dharwad', 'Shimoga'],
        'Kerala': ['Ernakulam', 'Thrissur', 'Palakkad', 'Kozhikode'],
        'Madhya Pradesh': ['Bhopal', 'Indore', 'Jabalpur', 'Gwalior', 'Ujjain'],
        'Maharashtra': ['Pune', 'Nagpur', 'Nashik', 'Kolhapur', 'Aurangabad'],
        'Manipur': ['Imphal East', 'Imphal West', 'Thoubal'],
        'Meghalaya': ['East Khasi Hills', 'West Garo Hills'],
        'Mizoram': ['Aizawl', 'Lunglei'],
        'Nagaland': ['Kohima', 'Dimapur'],
        'Odisha': ['Cuttack', 'Ganjam', 'Puri', 'Balasore', 'Sambalpur'],
        'Punjab': ['Ludhiana', 'Amritsar', 'Patiala', 'Jalandhar', 'Bathinda'],
        'Rajasthan': ['Jaipur', 'Jodhpur', 'Udaipur', 'Kota', 'Bikaner'],
        'Sikkim': ['East Sikkim', 'West Sikkim'],
        'Tamil Nadu': ['Chennai', 'Coimbatore', 'Madurai', 'Thanjavur', 'Salem'],
        'Telangana': ['Hyderabad', 'Warangal', 'Karimnagar', 'Nizamabad'],
        'Tripura': ['West Tripura', 'South Tripura'],
        'Uttar Pradesh': ['Lucknow', 'Agra', 'Varanasi', 'Kanpur', 'Meerut', 'Allahabad'],
        'Uttarakhand': ['Dehradun', 'Haridwar', 'Nainital', 'Udham Singh Nagar'],
        'West Bengal': ['Kolkata', 'Howrah', 'Burdwan', 'Midnapore', 'Murshidabad'],
        'Andaman and Nicobar Islands': ['South Andaman'],
        'Chandigarh': ['Chandigarh'],
        'Dadra and Nagar Haveli and Daman and Diu': ['Dadra and Nagar Haveli'],
        'Delhi': ['New Delhi', 'Central Delhi'],
        'Jammu and Kashmir': ['Srinagar', 'Jammu', 'Anantnag'],
        'Ladakh': ['Leh'],
        'Lakshadweep': ['Kavaratti'],
        'Puducherry': ['Puducherry', 'Karaikal']
    }

    crops = ['Rice', 'Wheat', 'Maize', 'Sugarcane', 'Cotton', 'Soybean',
             'Groundnut', 'Jowar', 'Bajra', 'Ragi', 'Pulses', 'Barley']

    seasons = ['Kharif', 'Rabi', 'Zaid', 'Summer', 'Monsoon', 'Winter']

    months = ['January', 'February', 'March', 'April', 'May', 'June',
              'July', 'August', 'September', 'October', 'November', 'December']

    soil_types = ['Alluvial', 'Black Cotton', 'Red', 'Laterite', 'Desert Sandy',
                  'Mountain', 'Saline', 'Peaty', 'Forest', 'Clay Loam']

    years = [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]

    season_months = {
        'Kharif': ['June', 'July', 'August', 'September', 'October'],
        'Rabi': ['October', 'November', 'December', 'January', 'February', 'March'],
        'Zaid': ['March', 'April', 'May', 'June'],
        'Summer': ['March', 'April', 'May'],
        'Monsoon': ['June', 'July', 'August', 'September'],
        'Winter': ['November', 'December', 'January', 'February']
    }

    crop_seasons = {
        'Rice': ['Kharif', 'Monsoon', 'Summer'],
        'Wheat': ['Rabi', 'Winter'],
        'Maize': ['Kharif', 'Rabi'],
        'Sugarcane': ['Kharif'],
        'Cotton': ['Kharif'],
        'Soybean': ['Kharif', 'Monsoon'],
        'Groundnut': ['Kharif', 'Zaid'],
        'Jowar': ['Kharif', 'Rabi'],
        'Bajra': ['Kharif', 'Summer'],
        'Ragi': ['Kharif'],
        'Pulses': ['Rabi', 'Kharif'],
        'Barley': ['Rabi', 'Winter']
    }

    # State soil mapping
    state_soils = {
        'Punjab': ['Alluvial'], 'Haryana': ['Alluvial', 'Desert Sandy'],
        'Uttar Pradesh': ['Alluvial', 'Clay Loam'], 'West Bengal': ['Alluvial', 'Peaty'],
        'Andhra Pradesh': ['Black Cotton', 'Red', 'Alluvial'],
        'Tamil Nadu': ['Red', 'Alluvial', 'Laterite', 'Black Cotton'],
        'Kerala': ['Laterite', 'Forest'], 'Karnataka': ['Red', 'Black Cotton', 'Laterite'],
        'Maharashtra': ['Black Cotton', 'Red', 'Laterite'],
        'Gujarat': ['Black Cotton', 'Alluvial', 'Desert Sandy'],
        'Rajasthan': ['Desert Sandy', 'Alluvial', 'Saline'],
        'Madhya Pradesh': ['Black Cotton', 'Alluvial', 'Red'],
        'Bihar': ['Alluvial', 'Clay Loam'],
        'Odisha': ['Red', 'Laterite', 'Alluvial'],
        'Telangana': ['Black Cotton', 'Red'],
        'Chhattisgarh': ['Red', 'Laterite'],
        'Jharkhand': ['Red', 'Forest'],
        'Assam': ['Alluvial', 'Forest'],
        'Himachal Pradesh': ['Mountain', 'Forest'],
        'Uttarakhand': ['Mountain', 'Forest', 'Alluvial'],
    }

    # Productivity tiers
    high = ['Punjab', 'Haryana', 'Uttar Pradesh', 'West Bengal', 'Andhra Pradesh',
            'Tamil Nadu', 'Kerala', 'Telangana']
    mid = ['Maharashtra', 'Karnataka', 'Gujarat', 'Madhya Pradesh', 'Bihar',
           'Odisha', 'Chhattisgarh', 'Jharkhand', 'Uttarakhand', 'Assam']

    data = []

    for state, districts in state_districts.items():
        for crop in crops:
            valid_seasons = crop_seasons.get(crop, ['Kharif'])
            for year in years:
                # Not every crop in every state every year, but keep 85% to ensure data density
                if random.random() < 0.15:
                    continue

                district = random.choice(districts)
                season = random.choice(valid_seasons)
                month = random.choice(season_months.get(season, months))
                day = random.randint(1, 28)
                soil = random.choice(state_soils.get(state, random.sample(soil_types, 2)))

                if state in high:
                    area = random.uniform(5000, 500000)
                    base_yield = random.uniform(15, 38)
                    rain = random.uniform(500, 1500)
                    fert = random.uniform(100, 300)
                elif state in mid:
                    area = random.uniform(2000, 300000)
                    base_yield = random.uniform(8, 25)
                    rain = random.uniform(300, 1200)
                    fert = random.uniform(60, 220)
                else:
                    area = random.uniform(500, 80000)
                    base_yield = random.uniform(2, 15)
                    rain = random.uniform(80, 800)
                    fert = random.uniform(15, 130)

                # Add some crop-specific variance
                if crop in ['Sugarcane']:
                    base_yield *= random.uniform(1.5, 3.0)
                elif crop in ['Cotton']:
                    base_yield *= random.uniform(0.3, 0.7)

                production = area * base_yield / 1000  # in thousand tonnes scale

                doc = {
                    'state': state,
                    'district': district,
                    'crop': crop,
                    'year': year,
                    'season': season,
                    'month': month,
                    'date': f"{year}-{months.index(month)+1:02d}-{day:02d}",
                    'area_hectares': round(area, 2),
                    'production_tonnes': round(production, 2),
                    'yield_tonnes_per_ha': round(base_yield, 2),
                    'rainfall_mm': round(rain, 2),
                    'fertilizer_kg_per_ha': round(fert, 2),
                    'soil_type': soil
                }
                data.append(doc)

    # Ensure we have 3000+ rows by adding more for major states
    while len(data) < 3200:
        state = random.choice(high + mid)
        districts = state_districts[state]
        crop = random.choice(crops)
        year = random.choice(years)
        season = random.choice(crop_seasons.get(crop, ['Kharif']))
        month = random.choice(season_months.get(season, months))
        day = random.randint(1, 28)
        soil = random.choice(state_soils.get(state, ['Alluvial']))
        area = random.uniform(3000, 400000)
        base_yield = random.uniform(10, 35)
        rain = random.uniform(300, 1400)
        fert = random.uniform(80, 280)
        production = area * base_yield / 1000

        data.append({
            'state': state, 'district': random.choice(districts),
            'crop': crop, 'year': year, 'season': season, 'month': month,
            'date': f"{year}-{months.index(month)+1:02d}-{day:02d}",
            'area_hectares': round(area, 2), 'production_tonnes': round(production, 2),
            'yield_tonnes_per_ha': round(base_yield, 2), 'rainfall_mm': round(rain, 2),
            'fertilizer_kg_per_ha': round(fert, 2), 'soil_type': soil
        })

    col.insert_many(data)
    print(f"Successfully inserted {len(data)} records into agri_db.crop_yields")
    print(f"Columns: state, district, crop, year, season, month, date, area_hectares, production_tonnes, yield_tonnes_per_ha, rainfall_mm, fertilizer_kg_per_ha, soil_type")

if __name__ == "__main__":
    try:
        seed_db()
    except Exception as e:
        print(f"Failed to seed db: {e}")
