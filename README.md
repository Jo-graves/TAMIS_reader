# TAMIS Reader

## Purpose
TAMIS_reader converts raw measurement report files from the [Texas Air Monitoring Information System (TAMIS)](https://www17.tceq.texas.gov/tamis/index.cfm?fuseaction=home.welcome) into human-interpretable polars dataframes. \
\
**Example**

```
Transaction Type,Action,State Cd,County Cd,Site ID,Parameter Cd,POC,Dur Cd,Unit Cd,Meth Cd,Date,Time,Value,Null Data Cd,Col Freq,Mon Protocol ID,Qual Cd 1,Qual Cd 2,Qual Cd 3,Qual Cd 4,Qual Cd 5,Qual Cd 6,Qual Cd 7,Qual Cd 8,Qual Cd 9,Qual Cd 10,Alternate MDL,Uncertainty Value
RD,I,48,255,1070,43202,01,1,008,128,20250407,00:00,55.055,,,,,,,,,,,,,,,
RD,I,48,255,1070,43202,01,1,008,128,20250407,03:00,44.3327,,,,,,,,,,,,,,,
...
...
```
\
**becomes**

```
┌────────────┬───────────┬─────────┬───────────┬───┬───────────┬───────────┬───────────┬───────────┐
│ Datetime   ┆ Site Name ┆ Site ID ┆ TAMIS     ┆ … ┆ TAMIS 1,2,┆ TAMIS Wind┆ TAMIS Wind┆ TAMIS     │
│ ---        ┆ ---       ┆ ---     ┆ Ethane    ┆   ┆ 3-Trimeth ┆ Speed -   ┆ Direction ┆ Outdoor   │
│ datetime[μ ┆ str       ┆ i64     ┆ (ppbv)    ┆   ┆ ylbenzene ┆ Resultant ┆ -         ┆ Temperatu │
│ s,         ┆           ┆         ┆ ---       ┆   ┆ (p…       ┆ (m…       ┆ Resultan… ┆ re (Deg … │
│ Etc/GMT+6] ┆           ┆         ┆ f64       ┆   ┆ ---       ┆ ---       ┆ ---       ┆ ---       │
│            ┆           ┆         ┆           ┆   ┆ f64       ┆ f64       ┆ f64       ┆ f64       │
╞════════════╪═══════════╪═════════╪═══════════╪═══╪═══════════╪═══════════╪═══════════╪═══════════╡
│ 2025-04-07 ┆ Karnes    ┆ 1070    ┆ 55.055    ┆ … ┆ 0.0       ┆ 3.54543   ┆ 328.241   ┆ 52.3258   │
│ 00:00:00   ┆ County    ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ -06        ┆           ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ 2025-04-07 ┆ Karnes    ┆ 1070    ┆ 44.3327   ┆ … ┆ 0.0       ┆ 3.42917   ┆ 345.279   ┆ 49.3633   │
│ 03:00:00   ┆ County    ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ -06        ┆           ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ ....       ┆ ....      ┆ ....    ┆....       ┆   ┆ ....      ┆....       ┆ ....      ┆....       │
└────────────┴───────────┴─────────┴───────────┴───┴───────────┴───────────┴───────────┴───────────┘
```


## Acknowledgement
TAMIS is maintained by the [Texas Commission on Environmental Quality (TCEQ)](https://www.tceq.texas.gov/). From the [TCEQ website](https://www.tceq.texas.gov/airquality/monops): 

'The Clean Air Act provides for establishing national ambient air quality standards (NAAQS) for six commonly occurring air pollutants, or “criteria pollutants”, that can be harmful to public health and the environment. TCEQ monitors ambient air concentrations of these and other pollutants at stationary monitoring sites across the state... \[TAMIS] allows users to generate and download ambient air quality data collected at these monitoring stations.'


Many thanks to TCEQ for providing these services. 

## Disclaimer
I am not, nor is any part of this code, affiliated with the Texas Commission on Environmental Quality (TCEQ) or U.S. Environmental Protection Agency (EPA). This repository and any of the code or data within it is provided as-is, expressly for educational purposes, and does not reflect the opinions of the TCEQ or EPA. All post-processed data is provided as-is and does not carry an endorsement or review from either the TCEQ or EPA. 


## Installation



### To install the package:
1. Clone the repository into any location on your local filesystem using `git clone clone_path_from_github`
2. Activate a virtual environment (e.g., `conda activate my_env_name`)
3. Install conda to the virtual environment if it is not installed already `conda install anaconda::pip`
4. Run `pip install local_path/to/cloned/repo/TAMIS_reader`

### Example 
 
From the command line:
```
>>> cd /Path/to/Desktop                               # Change directory to Desktop
>>> conda activate my_virtual_environment             # activate virtual environment
>>> conda install anaconda::pip                       # Optional: install pip 
                                                      # (if not already installed) to 
                                                      # conda environment

>>> git clone https://github.com/this_repo            # Clone repo to cwd (Desktop)
>>> pip install /Path/to/Desktop/TAMIS_reader   # Install package to virtual environment
```
pip needs just the filepath to the directory holding the setup.py and *.toml files to install the package. 


**Disclaimer**: Previously, this repository could be cloned and used without installing it as a package. As of v3.0.1, the methods for accessing the raw air quality system (AQS) codes included with the repository have been updated requiring the package to be installed following the instructions above.

## Data Access
Data can be accessed at the [TAMIS data request page](https://www17.tceq.texas.gov/tamis/index.cfm?fuseaction=report.main) using the "Raw Data Report (AQS)" selection from the "Select Report" prompt:


> Landing page
> 
> <img width="822" height="249" alt="image" src="https://github.com/user-attachments/assets/2fc065bf-6fe0-4ebc-a0e0-e9e50e3ef50b" />

**Reference**: Texas Comission on Environmental Quality, https://www17.tceq.texas.gov/tamis/index.cfm?fuseaction=report.main, accessed: 01/04/2026

\
After submitting the request form, a text (.txt) file will be available for download. This file contains the TAMIS measurements and is reported using the [EPA Air Quality System (AQS) reporting format](https://aqs.epa.gov/aqsweb/documents/TransactionFormats.html). Additional information is [provided by the TCEQ](https://www17.tceq.texas.gov/tamis/index.cfm?fuseaction=report.terms&rt=3381).


### GeoTAM Viewer
The [geoTAM viewer](https://tceq.maps.arcgis.com/apps/webappviewer/index.html?id=ab6f85198bda483a997a6956a8486539) is a useful resource for visualizing how TAMIS air quality monitors are spatially distributed. Measurement sites are also color-coded to indicate which species are measured at each location:

<img width="1369" height="876" alt="image" src="https://github.com/user-attachments/assets/d8ec705d-0104-41dc-a22b-bab645fe5aa3" />

**Reference**: Texas Comission on Environmental Quality, https://tceq.maps.arcgis.com/apps/webappviewer/index.html?id=ab6f85198bda483a997a6956a8486539, accessed: 01/04/2026

## Data formats 

The data returned from the **raw AQS report request** are stored in [long format](https://www.statology.org/long-vs-wide-data/) and are described using the [EPA Air Quality System (AQS) reporting format](https://aqs.epa.gov/aqsweb/documents/TransactionFormats.html). TAMIS_reader processes this data and returns it in a combined long and wide format to streamline time series analysis. Measured variables (as time series) are stored in columns, and descriptive information about the site and measurement type are stored in rows (Figure 1). If, for example, wind speed data is requested from two different monitors, the post-processed data will include duplicate timestamps representing measurements at each location. Data can be selected from either site by filtering the output dataframe on the "Site ID" column.

<img width="890" height="253" alt="image" src="https://github.com/user-attachments/assets/eddcd2d6-3545-405b-8233-091eb327a6a5" />

**Figure 1.** Example TAMIS_reader output

### Note on duplicate measurements 
Some TAMIS monitoring locations collect measurements of individual variables using multiple techniques (e.g., ethane measurements from automated gas chromatography and canister methods). AQS reports include a measurement method code and a [parameter occurrence code (POC)](https://www.epa.gov/outdoor-air-quality-data/what-does-poc-number-refer) to distinguish between measurement methods. If only one method is being used to measure a parameter at a specific location, the POC for that variable defaults to 01. 
TAMIS_reader includes the POC in place of the measurement method when returning the processed dataframe so that variables measured with disparate measurement methods (e.g., wind speed and VOC concentrations) can be aligned in time. However, the POC will still alert the user that multiple techniques are being used for a specific variable if that is the case. If desired, TAMIS_reader can be configured to return the actual measurement methods instead of the POC. Additional information is provided in [the docs](./docs/data_output_information.md).


## Reference tables
Several reference tables are included in the package for converting the raw air quality system (AQS) code to their descriptions. Additional information is provided in the [docs](./docs/reference_table_information.md).


## Using the package

The primary function is:
### read_tamis()

It is used to read raw TAMIS data files and convert them to a polars dataframe with human-interpretable data descriptions. The polars dataframe can be returned directly or saved to .csv or .gzip (parquet) file formats. 

Parameters
-----------
    filepath: str | Path
        filepath or Path to TAMIS 
        report to read and process
    
    tzone_in: str
        Timezone code for date and times being read in. TAMIS data is presented in LST. 
        Default: Etc/GMT+6

    tzone_out: str
        Timezone code output data is converted to.
        Default: Etc/GMT+6

    include_methods: bool
        Whether to include the actual methods instead of the parameter occurence code (POC) in the output.
        Default: False

    save: bool
        Whether to save the data to a file or not. If true, the processed file is saved to the same path as the original .txt file with an updated file extension (.csv or .gzip)
        Default: False
    
    saved_file_type:
        Options: "parquet" or "csv"
        Save file as either csv or parquet (.gzip) file format. Parquet maintains datetime information precluding the need  for datetime conversions after reading in the data to polars or pandas later.  

    **kwargs: str
        Additional arguments passed to tzone conversion. See polars_convert_data_and_time_columns_to_datetime().


Returns
---------
    pl.Dataframe
        polars dataframe in wide format containing TAMIS records with descriptive column names

Example use
------------

Sample data from raw TAMIS report: 
```
AQS Raw Data (RD) Transaction Report, Version 1.6, 3/11/2011
Run By: TAMIS User
Run Date: 08/29/2025 16:58:22,  Run Time:      3.00 seconds
Fields Delimited by: ,  Action: I  Caution!  This report does not use the pipe (|) delimiter required in AQS Transaction reports.
Measurements reported from: 04/07/2025 00:00:00 up to but not including: 04/22/2025 00:00:00
Sample Duration Code: 1  Report in AQS Units: N
Report only valid data: Y  Validation levels included (0,1,2,3): 3
Only allow AQS codes: N  Column headings included: Y
Report Missing Measurements: N  Check for Negative Measurements: N
Comment: 
Transaction Type,Action,State Cd,County Cd,Site ID,Parameter Cd,POC,Dur Cd,Unit Cd,Meth Cd,Date,Time,Value,Null Data Cd,Col Freq,Mon Protocol ID,Qual Cd 1,Qual Cd 2,Qual Cd 3,Qual Cd 4,Qual Cd 5,Qual Cd 6,Qual Cd 7,Qual Cd 8,Qual Cd 9,Qual Cd 10,Alternate MDL,Uncertainty Value
RD,I,48,255,1070,43202,01,1,008,128,20250407,00:00,55.055,,,,,,,,,,,,,,,
RD,I,48,255,1070,43202,01,1,008,128,20250407,03:00,44.3327,,,,,,,,,,,,,,,
RD,I,48,255,1070,43202,01,1,008,128,20250407,04:00,35.5938,,,,,,,,,,,,,,,
RD,I,48,255,1070,43202,01,1,008,128,20250407,05:00,40.8661,,,,,,,,,,,,,,,
RD,I,48,255,1070,43202,01,1,008,128,20250407,06:00,41.76815,,,,,,,,,,,,,,,
RD,I,48,255,1070,43202,01,1,008,128,20250407,07:00,36.3294,,,,,,,,,,,,,,,
...
...
``` 
After installing the package, if the data is in a file with path "/path/to/tamis/data":

```
>>> import tamis_reader as tr
>>> from pathlib import Path
>>> filepath = Path('/path/to/tamis/data')

>>> df = tr.read_tamis(fpath = filepath, 
                                        tzone_in = "Etc/GMT+6", 
                                        tzone_out = "Etc/GMT+6",
                                        include_methods = False,
                                        save = False)
>>> df.columns
['Datetime', 'Site Name', 'Site ID', 'TAMIS Ethane (ppbv)', 'TAMIS Ethylene (ppbv)', ...,'TAMIS Wind Direction - Resultant (deg)', 'TAMIS Outdoor Temperature (Deg F)']


>>> df.head(5)

┌────────────┬───────────┬─────────┬───────────┬───┬───────────┬───────────┬───────────┬───────────┐
│ Datetime   ┆ Site Name ┆ Site ID ┆ Sample    ┆ … ┆ TAMIS 1,2,┆ TAMIS Wind┆ TAMIS Wind┆ TAMIS     │
│ ---        ┆ ---       ┆ ---     ┆ Duration  ┆   ┆ 3-Trimeth ┆ Speed -   ┆ Direction ┆ Outdoor   │
│ datetime[μ ┆ str       ┆ str     ┆ ---       ┆   ┆ ylbenzene ┆ Resultant ┆ -         ┆ Temperatu │
│ s,         ┆           ┆         ┆ str       ┆   ┆ (p…       ┆ (m…       ┆ Resultan… ┆ re (Deg … │
│ Etc/GMT+6] ┆           ┆         ┆           ┆   ┆ ---       ┆ ---       ┆ ---       ┆ ---       │
│            ┆           ┆         ┆           ┆   ┆ f64       ┆ f64       ┆ f64       ┆ f64       │
╞════════════╪═══════════╪═════════╪═══════════╪═══╪═══════════╪═══════════╪═══════════╪═══════════╡
│ 2025-04-07 ┆ Karnes    ┆ 01070   ┆ 1 HOUR    ┆ … ┆ 0.0       ┆ 3.54543   ┆ 328.241   ┆ 52.3258   │
│ 00:00:00   ┆ County    ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ -06        ┆           ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ 2025-04-07 ┆ Karnes    ┆ 01070   ┆ 1 HOUR    ┆ … ┆ 0.0       ┆ 3.42917   ┆ 345.279   ┆ 49.3633   │
│ 03:00:00   ┆ County    ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ -06        ┆           ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ 2025-04-07 ┆ Karnes    ┆ 01070   ┆ 1 HOUR    ┆ … ┆ 0.0       ┆ 5.29942   ┆ 319.843   ┆ 47.1892   │
│ 04:00:00   ┆ County    ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ -06        ┆           ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ 2025-04-07 ┆ Karnes    ┆ 01070   ┆ 1 HOUR    ┆ … ┆ 0.0       ┆ 5.49455   ┆ 324.205   ┆ 45.5842   │
│ 05:00:00   ┆ County    ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ -06        ┆           ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ 2025-04-07 ┆ Karnes    ┆ 01070   ┆ 1 HOUR    ┆ … ┆ 0.0       ┆ 3.91333   ┆ 318.764   ┆ 45.3275   │
│ 06:00:00   ┆ County    ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
│ -06        ┆           ┆         ┆           ┆   ┆           ┆           ┆           ┆           │
└────────────┴───────────┴─────────┴───────────┴───┴───────────┴───────────┴───────────┴───────────┘
```
Saving
-------
```
>>> df = tr.read_tamis(fpath = filepath, 
                                        tzone_in = "Etc/GMT+6", 
                                        tzone_out = "Etc/GMT+6",
                                        save = True, 
                                        saved_file_type = "parquet")

Processed file saved to: /path/to/filepath.gzip
```

## Additional documention

Additional documention can be found in the [docs](./docs/pydoc_docs.md)


