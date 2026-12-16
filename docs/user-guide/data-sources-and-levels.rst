.. _data-sources-and-levels:

****************************
Data Sources and Data Levels
****************************

Overview
========

REACH dosimeter data progresses through multiple processing stages, from raw instrument measurements to science-ready products. 
This page describes the different data sources and processing levels available.

Data Sources
============

REACH data originates from two parallel processing pipelines at The Aerospace Corporation and is archived in multiple locations.

Unified Data Library (UDL) Pipeline
-----------------------------------

The UDL (Unified Data Library) pipeline is Aerospace's standard data processing pipeline that converts raw instrument telemetry into scientific data products. 

- **Data Format**: CSV files with one file per day containing all 32 spacecraft
- **Update Frequency**: Daily uploads to the Unified Data Library
- **Characteristics**: 
  - Processes raw counts into physical units (dose rates)
  - Provides standardized quality flags per dosimeter
  - Includes basic ephemeris data (latitude, longitude, altitude)
- **Limitations**: 
  - Occasionally drops packets or chunks of data
  - May have gaps in coverage during certain periods

Legacy Pipeline
---------------

The Legacy pipeline is an internal Aerospace processing system that pre-dates the UDL pipeline.

- **Data Format**: CSV files, one file per spacecraft per day (up to 32 files per day)
- **Characteristics**:
  - More complete data with fewer gaps
  - Includes extended scientific metadata (flux measurements, magnetic coordinates, L-shell values)
  - Includes housekeeping data (temperature, power monitoring)
  - Provides comprehensive quality flags per spacecraft
  - Higher data integrity and availability
- **Data Available**: 
  - Particle fluxes (proton and electron)
  - Magnetic field parameters (B-field strength, B-minimum, L-shell)
  - Regional information (Magnetic Local Time, invariant latitude, region codes)
  - Orbit status and enhanced quality indicators

Data Archives
--------------

Space Physics Data Facility (SPDF)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The `Space Physics Data Facility <https://spdf.gsfc.nasa.gov/>`_ (SPDF) is the official public archive for REACH data.

- **Archive Type**: NASA's official archival record
- **Content**: 
  - Full historical mission data
  - Legacy NetCDF products from earlier processing versions
  - Newest science-ready data products
- **Data Format**: CDF (Common Data Format) files for science-ready products
- **Access**: Available via the :class:`~swxsoc_reach.net.REACHClient` and SunPy's ``Fido`` interface
- **Best For**: Long-term archival, historical analysis, and published mission data

SWxSOC AWS S3 Buckets
~~~~~~~~~~~~~~~~~~~~~

The Space Weather SOC (SWxSOC) AWS S3 buckets serve as the staging area for recently processed data.

- **Archive Type**: Processing staging and near-real-time data
- **Content**: Most recent REACH data produced by the SWxSOC processing pipeline
- **Data Format**: CDF and CSV files
- **Update Frequency**: Daily with new data
- **Access**: Via the generic :class:`~swxsoc.net.client.SWXSOCClient`
- **Requirements**: AWS credentials (see :ref:`retrieving_data` for details)
- **Best For**: Real-time and near-real-time analysis, most recent data before SPDF archival

Data Processing Levels
======================

REACH data is processed through multiple levels, each adding value or transforming the data for different science applications. The pipeline produces several complementary product types at each level.

Level 0 (L0) - Raw Tracks
--------------------------

**Definition**: Raw instrument telemetry data with minimal processing.

- **Source**: 
  - UDL TRACK data (all satellites, daily, 5-second cadence) as CSV
  - Legacy TRACK data (per satellite, daily, 5-second cadence) as CSV
  - Raw high-cadence data (10 Hz)
- **Format**: CSV files
- **Characteristics**:
  - Direct instrument output with minimal calibration
  - Input to all higher-level processing

Level 1 (L1) - Tracks
------------------------------------

**Definition**: Track data in physical units.

L1 5-Second Tracks
~~~~~~~~~~~~~~~~~~~

- **Format**: CDF (Common Data Format) files
- **Cadence**: 5-second resolution
- **Coverage**: Daily science files and hourly sliding window files
- **Source**: 
  - UDL data processed to L1C
  - Legacy data processed to L1
- **File Naming**: 
  - ``reach_all_5s_l1_20240101_v1.0.0.cdf`` (daily)
  - ``reach_all_5s_l1_20240101T0100_v1.0.0.cdf`` (hourly)
- **Characteristics**:
  - Processed dose rates in rad/second
  - Ephemeris data (latitude, longitude, altitude, GEI coordinates)
  - Quality flags and uncertainty information
  - Instrument metadata and calibration information

Level 1G - GeoMaps
------------------

**Definition**: Geospatially binned dose rate maps derived from L1 track data.

- **Format**: CDF files
- **Temporal Coverage**: 
  - 1-hour rolling window maps
  - Daily aggregated maps
- **File Naming**: ``reach_<flavor>_1day_l1g_20240101_v1.0.0.cdf``
- **Characteristics**:
  - Global spatial distribution of measurements
  - Gridded data for regional analysis
  - Derived from L1 5-second tracks
  - By-flavor products showing individual dosimeter views (dose rates)

Level 1R - Regional Indices
----------------------------

**Definition**: Regional summary indices derived from L1 track data.

- **Format**: CDF files
- **Cadence**: 5-second resolution
- **File Naming**: ``reach_<flavor>_5s_l1r_20240101_v1.0.0.cdf``
- **Characteristics**:
  - Regional dose and flux summaries
  - Binned by geographic regions
  - Useful for regional space weather characterization

Level 2 (L2) - Derived Products
--------------------------------

**Definition**: Higher-level derived and analyzed data products built from L1 track data.

L2 15-Second Tracks
~~~~~~~~~~~~~~~~~~~

- **Format**: CDF files
- **Cadence**: 5-second resolution
- **Coverage**: Daily science files and hourly sliding window files
- **Source**: Legacy data processed with dose-rate-to-flux conversion
- **File Naming**: ``reach_all_5s_l2_20240101_v1.0.0.cdf``
- **Characteristics**:
  - Converted dose rates to equivalent flux measurements
  - Value-added product combining multiple parameters

Level 2G - GeoMaps
~~~~~~~~~~~~~~~~~~

- **Format**: CDF files
- **Temporal Coverage**: 
  - 1-hour rolling window maps
  - Daily aggregated maps
- **File Naming**: ``reach_<flavor>_l2g_1day_20240101_v1.0.0.cdf``
- **Characteristics**:
  - Geospatially binned L2 derived products
  - Global maps of converted flux measurements
  - 1-hour rolling and daily binning

Level 2R - Regional Indices
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Format**: CDF files
- **Cadence**: 5-second resolution
- **File Naming**: ``reach_<flavor>_5s_l2r_20240101_v1.0.0.cdf``
- **Characteristics**:
  - Regional summaries of L2 derived products
  - Regional binning of converted measurements

Related Documentation
======================

- :ref:`retrieving_data` — Instructions for accessing REACH data from different sources
- :ref:`data-objects-guide` — Working with REACH data objects in Python
- :ref:`constellation-guide` — REACH satellite constellation and sensor information
