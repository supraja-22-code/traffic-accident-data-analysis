"""
Traffic Accident Analysis Dashboard
Enhanced Version with Visualized Statistics and Impact Metrics
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Page config
st.set_page_config(
    page_title="Traffic Accident Analysis",
    page_icon="chart_with_upwards_trend",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Mild Blue Background
st.markdown("""
<style>
    /* Main background - Mild Blue */
    .main {
        background-color: #E3F2FD;
    }
    
    .stApp {
        background-color: #E3F2FD;
    }
    
    /* Headers */
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1565C0;
        text-align: center;
        padding: 1rem 0;
        background-color: #BBDEFB;
        border-radius: 0.5rem;
        margin-bottom: 2rem;
    }
    
    .sub-header {
        font-size: 1.5rem;
        color: #1976D2;
        padding: 0.5rem 0;
        font-weight: 600;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #BBDEFB;
    }
    
    /* Info boxes */
    .info-box {
        background-color: #E1F5FE;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #0288D1;
        margin: 1rem 0;
    }
    
    /* Impact box styling */
    .impact-box {
        background-color: #FFF3E0;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border-left: 6px solid #FF6F00;
        margin: 1rem 0;
    }
    
    /* Button styling */
    .stButton>button {
        background-color: #1976D2;
        color: white;
        border-radius: 0.5rem;
        border: none;
        padding: 0.5rem 2rem;
        font-weight: 600;
    }
    
    .stButton>button:hover {
        background-color: #1565C0;
    }
</style>
""", unsafe_allow_html=True)

# Load data with caching
@st.cache_data
def load_data():
    """Load and cache the preprocessed data"""
    df = pd.read_csv('processed_accidents.csv')
    df['DateTime'] = pd.to_datetime(df['DateTime'])
    return df

def calculate_impact_stats(df):
    """Calculate impact statistics"""
    total_accidents = len(df)
    total_casualties = df['Number_of_Casualties'].sum()
    severe_accidents = df['IsSevere'].sum()
    fatal_accidents = (df['Accident_Severity'] == 1).sum()
    
    # Estimated economic impact (assumption: ₹10 lakh per accident avg)
    economic_impact = total_accidents * 10  # In lakhs
    
    return {
        'total_accidents': total_accidents,
        'total_casualties': int(total_casualties),
        'severe_accidents': int(severe_accidents),
        'fatal_accidents': int(fatal_accidents),
        'economic_impact': economic_impact
    }

def main():
    # Header
    st.markdown('<h1 class="main-header">Traffic Accident Analysis Dashboard</h1>', unsafe_allow_html=True)
    st.markdown("### Comprehensive Analysis with Dynamic Filtering")
    
    # Load data
    try:
        df = load_data()
        
        # Calculate overall impact stats
        impact_stats = calculate_impact_stats(df)
        
        # IMPACT STATISTICS AT TOP
        st.markdown("---")
        st.markdown('<h2 class="sub-header">Overall Impact Assessment</h2>', unsafe_allow_html=True)
        
        st.markdown('<div class="impact-box">', unsafe_allow_html=True)
        
        impact_col1, impact_col2, impact_col3, impact_col4, impact_col5 = st.columns(5)
        
        with impact_col1:
            st.metric(
                label="Total Accidents",
                value=f"{impact_stats['total_accidents']:,}",
                help="Total number of accidents in dataset"
            )
        
        with impact_col2:
            st.metric(
                label="Total Casualties",
                value=f"{impact_stats['total_casualties']:,}",
                help="Total people injured or killed"
            )
        
        with impact_col3:
            st.metric(
                label="Severe Accidents",
                value=f"{impact_stats['severe_accidents']:,}",
                delta=f"{(impact_stats['severe_accidents']/impact_stats['total_accidents']*100):.1f}%",
                help="Fatal + Serious accidents"
            )
        
        with impact_col4:
            st.metric(
                label="Fatal Accidents",
                value=f"{impact_stats['fatal_accidents']:,}",
                delta=f"{(impact_stats['fatal_accidents']/impact_stats['total_accidents']*100):.1f}%",
                delta_color="inverse",
                help="Accidents resulting in death"
            )
        
        with impact_col5:
            st.metric(
                label="Estimated Economic Impact",
                value=f"₹{impact_stats['economic_impact']:,} L",
                help="Estimated cost (₹10L per accident avg)"
            )
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # SIDEBAR FILTERS
        st.sidebar.title("Interactive Filters")
        st.sidebar.markdown("---")
        
        # Severity Filter
        st.sidebar.subheader("Filter by Severity")
        severity_options = ['All'] + sorted(df['Severity_Label'].unique().tolist())
        selected_severity = st.sidebar.multiselect(
            "Select Severity Levels",
            options=severity_options,
            default=['All']
        )
        
        # Time Period Filter
        st.sidebar.subheader("Filter by Time Period")
        time_options = ['All'] + sorted(df['TimeOfDay'].unique().tolist())
        selected_time = st.sidebar.multiselect(
            "Select Time of Day",
            options=time_options,
            default=['All']
        )
        
        # Day of Week Filter
        st.sidebar.subheader("Filter by Day")
        day_order = ['All', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        selected_days = st.sidebar.multiselect(
            "Select Days of Week",
            options=day_order,
            default=['All']
        )
        
        # Weather Filter
        st.sidebar.subheader("Filter by Weather")
        weather_options = ['All'] + sorted(df['Weather_Simple'].unique().tolist())
        selected_weather = st.sidebar.multiselect(
            "Select Weather Conditions",
            options=weather_options,
            default=['All']
        )
        
        # Light Conditions Filter
        st.sidebar.subheader("Filter by Light")
        light_options = ['All'] + sorted(df['Light_Simple'].unique().tolist())
        selected_light = st.sidebar.multiselect(
            "Select Light Conditions",
            options=light_options,
            default=['All']
        )
        
        # Location Type Filter
        st.sidebar.subheader("Filter by Location")
        location_options = ['All', 'Urban', 'Rural']
        selected_location = st.sidebar.selectbox(
            "Select Location Type",
            options=location_options
        )
        
        # Speed Category Filter
        st.sidebar.subheader("Filter by Speed")
        speed_options = ['All'] + sorted(df['SpeedCategory'].unique().tolist())
        selected_speed = st.sidebar.multiselect(
            "Select Speed Categories",
            options=speed_options,
            default=['All']
        )
        
        # Hour Range Filter
        st.sidebar.subheader("Filter by Hour Range")
        hour_range = st.sidebar.slider(
            "Select Hour Range",
            min_value=0,
            max_value=23,
            value=(0, 23)
        )
        
        # Apply Filters Button
        st.sidebar.markdown("---")
        if st.sidebar.button("Reset All Filters", use_container_width=True):
            st.rerun()
        
        # APPLY FILTERS TO DATA
        filtered_df = df.copy()
        
        if 'All' not in selected_severity and selected_severity:
            filtered_df = filtered_df[filtered_df['Severity_Label'].isin(selected_severity)]
        
        if 'All' not in selected_time and selected_time:
            filtered_df = filtered_df[filtered_df['TimeOfDay'].isin(selected_time)]
        
        if 'All' not in selected_days and selected_days:
            filtered_df = filtered_df[filtered_df['DayOfWeek_Label'].isin(selected_days)]
        
        if 'All' not in selected_weather and selected_weather:
            filtered_df = filtered_df[filtered_df['Weather_Simple'].isin(selected_weather)]
        
        if 'All' not in selected_light and selected_light:
            filtered_df = filtered_df[filtered_df['Light_Simple'].isin(selected_light)]
        
        if selected_location != 'All':
            filtered_df = filtered_df[filtered_df['UrbanRural_Label'] == selected_location]
        
        if 'All' not in selected_speed and selected_speed:
            filtered_df = filtered_df[filtered_df['SpeedCategory'].isin(selected_speed)]
        
        filtered_df = filtered_df[(filtered_df['Hour'] >= hour_range[0]) & 
                                  (filtered_df['Hour'] <= hour_range[1])]
        
        # DISPLAY FILTER SUMMARY
        st.markdown('<div class="info-box">', unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"**Showing:** {len(filtered_df):,} of {len(df):,} accidents")
        with col2:
            filter_pct = (len(filtered_df) / len(df)) * 100
            st.markdown(f"**Percentage:** {filter_pct:.1f}% of total data")
        with col3:
            if len(filtered_df) == 0:
                st.markdown("**Status:** No data matches filters")
            else:
                st.markdown("**Status:** Filters applied successfully")
        st.markdown('</div>', unsafe_allow_html=True)
        
        if len(filtered_df) == 0:
            st.warning("No data matches the selected filters. Please adjust your filter criteria.")
            return
        
        st.markdown("---")
        
        # KEY METRICS (DYNAMIC)
        st.markdown('<h2 class="sub-header">Key Statistics</h2>', unsafe_allow_html=True)
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric(
                label="Total Accidents",
                value=f"{len(filtered_df):,}",
                delta=f"{len(filtered_df) - len(df):,} from total"
            )
        
        with col2:
            severe_pct = (filtered_df['IsSevere'].sum() / len(filtered_df)) * 100
            baseline_severe = (df['IsSevere'].sum() / len(df)) * 100
            st.metric(
                label="Severe Rate",
                value=f"{severe_pct:.1f}%",
                delta=f"{severe_pct - baseline_severe:+.1f}% vs baseline"
            )
        
        with col3:
            avg_casualties = filtered_df['Number_of_Casualties'].mean()
            baseline_casualties = df['Number_of_Casualties'].mean()
            st.metric(
                label="Avg Casualties",
                value=f"{avg_casualties:.2f}",
                delta=f"{avg_casualties - baseline_casualties:+.2f} vs baseline"
            )
        
        with col4:
            avg_vehicles = filtered_df['Number_of_Vehicles'].mean()
            st.metric(
                label="Avg Vehicles",
                value=f"{avg_vehicles:.2f}"
            )
        
        with col5:
            unique_locations = filtered_df[['latitude', 'longitude']].drop_duplicates().shape[0]
            st.metric(
                label="Unique Locations",
                value=f"{unique_locations:,}"
            )
        
        st.markdown("---")
        
        # VISUALIZATION SECTION
        st.markdown('<h2 class="sub-header">Dynamic Visualizations</h2>', unsafe_allow_html=True)
        
        # Two columns for charts
        col1, col2 = st.columns(2)
        
        with col1:
            # Severity Distribution
            st.markdown("#### Accident Severity Distribution")
            severity_counts = filtered_df['Severity_Label'].value_counts()
            fig = px.pie(
                values=severity_counts.values,
                names=severity_counts.index,
                color_discrete_sequence=['#4CAF50', '#FF9800', '#F44336'],
                hole=0.4
            )
            fig.update_traces(textposition='inside', textinfo='percent+label')
            fig.update_layout(
                showlegend=True,
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Hourly Distribution
            st.markdown("#### Accidents by Hour")
            hourly = filtered_df.groupby('Hour').size().reset_index(name='Count')
            fig = px.bar(
                hourly,
                x='Hour',
                y='Count',
                color='Count',
                color_continuous_scale='Blues'
            )
            fig.update_layout(
                xaxis_title="Hour (24h)",
                yaxis_title="Number of Accidents",
                showlegend=False,
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Full width visualizations
        col1, col2 = st.columns(2)
        
        with col1:
            # Weather Impact
            st.markdown("#### Weather Conditions Impact")
            weather_stats = filtered_df.groupby('Weather_Simple').agg({
                'Accident_Index': 'count',
                'IsSevere': 'mean'
            }).reset_index()
            weather_stats.columns = ['Weather', 'Count', 'Severe_Rate']
            weather_stats['Severe_Rate'] = weather_stats['Severe_Rate'] * 100
            
            fig = go.Figure()
            fig.add_trace(go.Bar(
                name='Total Accidents',
                x=weather_stats['Weather'],
                y=weather_stats['Count'],
                marker_color='#42A5F5',
                yaxis='y'
            ))
            fig.add_trace(go.Scatter(
                name='Severe Rate (%)',
                x=weather_stats['Weather'],
                y=weather_stats['Severe_Rate'],
                marker_color='#EF5350',
                yaxis='y2',
                mode='lines+markers',
                line=dict(width=3)
            ))
            
            fig.update_layout(
                yaxis=dict(title="Number of Accidents"),
                yaxis2=dict(title="Severe Rate (%)", overlaying='y', side='right'),
                xaxis=dict(title="Weather Condition"),
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                hovermode='x unified'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Time of Day Analysis - CUSTOM COLORS
            st.markdown("#### Time of Day Analysis")
            time_stats = filtered_df.groupby('TimeOfDay').agg({
                'Accident_Index': 'count',
                'IsSevere': 'mean'
            }).reset_index()
            time_stats.columns = ['TimeOfDay', 'Count', 'Severe_Rate']
            time_stats['Severe_Rate'] = time_stats['Severe_Rate'] * 100
            
            # Sort by count to assign colors properly
            time_stats_sorted = time_stats.sort_values('Count', ascending=False).reset_index(drop=True)
            
            # Assign custom colors based on count ranking
            color_map = {
                0: '#F44336',  # Red (highest)
                1: '#FF9800',  # Orange (second)
                2: '#FFEB3B',  # Yellow (third)
                3: '#4CAF50'   # Green (lowest)
            }
            
            # Create a list of colors for each bar in original order
            colors = []
            for time_period in time_stats['TimeOfDay']:
                rank = time_stats_sorted[time_stats_sorted['TimeOfDay'] == time_period].index[0]
                colors.append(color_map[rank])
            
            fig = go.Figure()
            fig.add_trace(go.Bar(
                x=time_stats['TimeOfDay'],
                y=time_stats['Count'],
                marker_color=colors,
                text=time_stats['Count'],
                textposition='outside',
                texttemplate='%{text}',
                hovertemplate='<b>%{x}</b><br>Count: %{y}<br>Severe Rate: %{customdata:.1f}%<extra></extra>',
                customdata=time_stats['Severe_Rate']
            ))
            
            fig.update_layout(
                xaxis_title="Time of Day",
                yaxis_title="Number of Accidents",
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                showlegend=False
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Additional Analysis Section
        st.markdown("---")
        st.markdown('<h2 class="sub-header">Detailed Analysis</h2>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Day of Week Pattern
            st.markdown("#### Day of Week Pattern")
            dow_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
            dow_data = filtered_df['DayOfWeek_Label'].value_counts().reindex(dow_order, fill_value=0)
            
            fig = px.bar(
                x=dow_data.index,
                y=dow_data.values,
                color=dow_data.values,
                color_continuous_scale='Blues'
            )
            fig.update_layout(
                xaxis_title="Day of Week",
                yaxis_title="Number of Accidents",
                showlegend=False,
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Speed vs Severity
            st.markdown("#### Speed Category vs Severity")
            speed_stats = filtered_df.groupby('SpeedCategory')['IsSevere'].agg(['mean', 'count']).reset_index()
            speed_stats.columns = ['Speed', 'Severe_Rate', 'Count']
            speed_stats['Severe_Rate'] = speed_stats['Severe_Rate'] * 100
            
            fig = go.Figure()
            fig.add_trace(go.Bar(
                x=speed_stats['Speed'],
                y=speed_stats['Severe_Rate'],
                marker_color='#1976D2',
                text=speed_stats['Severe_Rate'].round(1),
                textposition='outside',
                texttemplate='%{text}%'
            ))
            fig.update_layout(
                xaxis_title="Speed Category",
                yaxis_title="Severe Accident Rate (%)",
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # VISUALIZED STATISTICAL SUMMARY
        st.markdown("---")
        st.markdown('<h2 class="sub-header">Statistical Summary - Visualized</h2>', unsafe_allow_html=True)
        
        # Create three columns for visualized stats
        stat_col1, stat_col2, stat_col3 = st.columns(3)
        
        with stat_col1:
            st.markdown("#### Location Distribution")
            location_dist = filtered_df['UrbanRural_Label'].value_counts()
            
            fig = px.pie(
                values=location_dist.values,
                names=location_dist.index,
                color_discrete_sequence=['#1976D2', '#FF6F00'],
                hole=0.3
            )
            fig.update_traces(textposition='inside', textinfo='label+percent')
            fig.update_layout(
                showlegend=False,
                height=300,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                margin=dict(l=0, r=0, t=30, b=0)
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Show numbers below
            for loc, count in location_dist.items():
                pct = (count / len(filtered_df)) * 100
                st.write(f"**{loc}:** {count:,} ({pct:.1f}%)")
        
        with stat_col2:
            st.markdown("#### Weather Distribution")
            weather_dist = filtered_df['Weather_Simple'].value_counts().head(5)
            
            fig = px.bar(
                x=weather_dist.index,
                y=weather_dist.values,
                color=weather_dist.values,
                color_continuous_scale='Teal'
            )
            fig.update_layout(
                xaxis_title="",
                yaxis_title="Count",
                showlegend=False,
                height=300,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                margin=dict(l=0, r=0, t=30, b=0)
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Show numbers below
            for weather, count in weather_dist.items():
                pct = (count / len(filtered_df)) * 100
                st.write(f"**{weather}:** {count:,} ({pct:.1f}%)")
        
        with stat_col3:
            st.markdown("#### Light Conditions")
            light_dist = filtered_df['Light_Simple'].value_counts()
            
            fig = px.bar(
                x=light_dist.index,
                y=light_dist.values,
                color=light_dist.values,
                color_continuous_scale='YlOrRd'
            )
            fig.update_layout(
                xaxis_title="",
                yaxis_title="Count",
                showlegend=False,
                height=300,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                margin=dict(l=0, r=0, t=30, b=0)
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Show numbers below
            for light, count in light_dist.items():
                pct = (count / len(filtered_df)) * 100
                st.write(f"**{light}:** {count:,} ({pct:.1f}%)")
        
        # Footer
        st.markdown("---")
        st.markdown("""
        <div style='text-align: center; color: #546E7A; padding: 2rem 0;'>
            <p><b>Traffic Accident Analysis Dashboard</b> | Data Science Project 2024</p>
            <p>Dataset: 59,997 accidents | Period: 2018 | Region: India</p>
            <p><i>Use filters in the sidebar to explore different scenarios</i></p>
        </div>
        """, unsafe_allow_html=True)
        
    except FileNotFoundError:
        st.error("Data file not found. Please ensure 'processed_accidents.csv' is in the same directory.")
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")

if __name__ == "__main__":
    main()