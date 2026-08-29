# Traffic Accident Data Preprocessing

## 🎯 Project Overview

This preprocessing pipeline transforms raw traffic accident data into a clean, analysis-ready dataset for identifying accident-prone zones and analyzing causal factors.

### Dataset Information
- **Original Records**: 1,048,575 (with duplicates)
- **Cleaned Records**: 59,997 unique accidents
- **Time Period**: January 1 - December 31, 2018
- **Geographic Coverage**: India
- **Original Features**: 30 columns
- **Engineered Features**: 38 additional columns
- **Total Features**: 68 columns

---

## 📁 Files Included

1. **preprocessing.py** - Main preprocessing pipeline script
2. **data_exploration.py** - Data validation and exploration script
3. **processed_accidents.csv** - Final cleaned dataset (59,997 × 68)
4. **DATA_DICTIONARY.md** - Comprehensive feature documentation
5. **README.md** - This file

---

## 🔄 Preprocessing Pipeline

### Step 1: Data Loading
- Load 3 CSV files: Accidents, Casualties, Vehicles
- Initial inspection of structure and quality

### Step 2: Deduplication
- **Accidents**: 1,048,575 → 59,999 records (988,576 duplicates removed)
- **Vehicles**: 1,048,575 → 60,000 records (988,575 duplicates removed)
- **Casualties**: No duplicates found (59,998 records retained)

### Step 3: Missing Value Handling
- Remove 2 records with missing critical fields (lat/long/datetime)
- Replace -1 codes with NaN for consistency
- Fill missing LSOA codes with 'Unknown'
- **Final clean records**: 59,997

### Step 4: Datetime Parsing
Created 15 temporal features:
- Date components: Year, Month, Day, Quarter
- Time components: Hour, Minute
- Derived features: TimeOfDay, IsRushHour, IsWeekend
- Calendar features: DayOfYear, WeekOfYear, MonthName

### Step 5: Categorical Mapping
Mapped 10 categorical variables from numeric codes to labels:
- Severity (Fatal/Serious/Slight)
- Weather (Fine/Rain/Snow/Fog/Other)
- Light conditions (Daylight/Darkness)
- Road surface conditions
- Urban/Rural classification
- Road types and junction details

### Step 6: Feature Engineering

#### Risk Features (7 features)
- `IsSevere` - Binary severe accident indicator
- `MultiVehicle` - Multiple vehicles involved
- `MultiCasualty` - Multiple casualties
- `AdverseConditions` - Bad weather + darkness
- `HighSpeedAdverse` - High speed + bad weather
- `SpeedCategory` - Low/Medium/High speed zones

#### Aggregated Features (8 features)
- Merged casualty data: Total casualties, average age, gender distribution
- Merged vehicle data: Total vehicles, primary type, driver demographics

### Step 7: Validation
- Verify coordinate ranges (India boundaries)
- Confirm datetime validity (all in 2018)
- Check categorical value consistency
- Ensure no remaining duplicates

---

## 📊 Data Quality Metrics

### ✅ Completeness
- **100%** of records have all critical fields
- **0.98%** overall missing values (mostly in optional fields)
- **0** duplicate accident records
- **0** invalid coordinates

### 📈 Distribution Characteristics

| Feature | Distribution |
|---------|--------------|
| Severity | 86.6% Slight, 12.3% Serious, 1.1% Fatal |
| Location | 81.5% Urban, 18.5% Rural |
| Weather | 84% Fine, 12.7% Rain, 3.3% Other |
| Time | 36.2% Rush Hour, 24.5% Weekend |

---

## 🔍 Key Insights from Preprocessing

### 1. Temporal Patterns
- **Peak Hour**: 17:00 (5,165 accidents - 8.6%)
- **Peak Day**: Friday (9,792 accidents - 16.3%)
- **Lowest Day**: Sunday (6,544 accidents - 10.9%)

### 2. Severity Risk Factors

**Speed Impact**:
- Low (≤30 mph): 12.3% severe
- Medium (31-50 mph): 15.3% severe
- High (>50 mph): 19.3% severe
- **57% higher risk at high speeds**

**Time of Day**:
- Morning: 11.6% severe
- Afternoon: 12.1% severe
- Evening: 13.4% severe
- Night: 19.4% severe
- **67% higher risk at night**

**Location Type**:
- Urban: 12.3% severe
- Rural: 17.9% severe
- **45% higher risk in rural areas**

**Weather + Light**:
- Normal conditions: 13.3% severe
- Adverse conditions: 14.8% severe
- **11.6% higher risk in adverse conditions**

### 3. Geographic Distribution
- Top 10 local authorities account for 24.8% of all accidents
- Coordinate clusters suggest urban concentration
- Mean coordinates: (78.10°E, 22.08°N)

---

## 💻 How to Use

### Running the Preprocessing Pipeline

```bash
# Install required packages
pip install pandas numpy

# Run preprocessing
python preprocessing.py

# Output: processed_accidents.csv
```

### Exploring the Data

```bash
# Run exploration script
python data_exploration.py

# Outputs detailed statistics and validation results
```

### Loading in Your Analysis

```python
import pandas as pd

# Load preprocessed data
df = pd.read_csv('processed_accidents.csv')

# Example: Filter severe accidents in rush hour
severe_rush = df[(df['IsSevere'] == 1) & (df['IsRushHour'] == 1)]

# Example: Get accidents by time of day
night_accidents = df[df['TimeOfDay'] == 'Night']

# Example: Analyze weather impact
weather_severity = df.groupby('Weather_Simple')['IsSevere'].mean()
```

---

## 🎨 Ready for Streamlit App

The preprocessed data is **perfect** for building a Streamlit application with:

### 1. Accident Hotspot Maps
- Use `longitude`, `latitude` for mapping
- Color by `Severity_Label` or `IsSevere`
- Filter by `UrbanRural_Label`, `TimeOfDay`, etc.

### 2. Temporal Analysis
- Hour-by-hour trends using `Hour`
- Day-of-week patterns using `DayOfWeek_Label`
- Rush hour analysis using `IsRushHour`
- Seasonal trends using `Month` or `Quarter`

### 3. Causal Factor Analysis
- Weather impact: `Weather_Simple` vs `IsSevere`
- Light conditions: `Light_Simple` vs severity
- Speed analysis: `SpeedCategory` correlations
- Multi-factor: `AdverseConditions`, `HighSpeedAdverse`

### 4. Severity Prediction Model
Use features: `Speed_limit`, `Weather_Simple`, `Light_Simple`, `TimeOfDay`, 
`UrbanRural_Label`, `MultiVehicle`, `Junction_Detail`

Target: `IsSevere` or `Accident_Severity`

### 5. Risk Scoring Dashboard
Combine features to create risk scores by:
- Location (lat/long clusters)
- Time (hour + day combinations)
- Conditions (weather + light + speed)

---

## 📋 Feature Categories Reference

### For Quick Access:

**Critical Features** (always non-null):
- Accident_Index, longitude, latitude, DateTime, Severity_Label

**Temporal Analysis**:
- Hour, DayOfWeek_Label, MonthName, TimeOfDay, IsRushHour, IsWeekend

**Environmental**:
- Weather_Simple, Light_Simple, RoadSurface_Label

**Location**:
- UrbanRural_Label, Local_Authority_(District)

**Risk Indicators**:
- IsSevere, SpeedCategory, AdverseConditions, MultiVehicle

**Demographics**:
- Avg_Casualty_Age, Avg_Driver_Age, Male_Casualties, Male_Drivers

---

## 🎯 Next Steps

1. **Spatial Analysis**
   - Create heatmaps of accident density
   - Identify high-risk intersections/junctions
   - Cluster analysis for hotspot detection

2. **Predictive Modeling**
   - Build severity prediction models
   - Feature importance analysis
   - Risk scoring algorithm

3. **Dashboard Development**
   - Streamlit app with interactive filters
   - Real-time risk calculator
   - Comparative analysis tools

4. **Intervention Planning**
   - Prioritize locations for safety improvements
   - Identify most impactful interventions
   - Cost-benefit analysis framework

---

## 📝 Notes

- All categorical variables have been mapped to human-readable labels
- Temporal features support various time-based analyses
- Risk features enable quick filtering of high-risk scenarios
- Aggregated features provide rich context without joins
- Data is ready for both visualization and machine learning

---

## 🙋 Questions?

Refer to **DATA_DICTIONARY.md** for detailed feature descriptions and statistics.

---

**Preprocessing Complete ✅**  
*Data is clean, enriched, and ready for comprehensive traffic accident analysis!*
