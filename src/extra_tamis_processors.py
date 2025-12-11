# %%
from pathlib import Path
import pandas as pd
import tamis_reader as tr
import importlib

importlib.reload(tgp)
from importlib import resources


def pull_extras_data(ref_dir, ref_file):
    with resources.path(ref_dir, ref_file) as ref_path:
        return ref_path, pd.read_table(ref_path)


#### Extras
def convert_ref_files_to_csv():
    """Processes .txt reference files from TCEQ Geotam website to csv for easier reading in main module.
    The package comes with files that have already been processed. This script is just included as a reference
    """

    params, tamis_keys = pull_extras_data("ref_files", "tamis_parameters.txt")
    units, tamis_units = pull_extras_data("ref_files", "tamis_units.txt")
    site_info, tamis_site_info = pull_extras_data("ref_files", "tamis_site_locations.txt")
    sample_durations, tamis_sample_durations = pull_extras_data(
        "ref_files", "sample_durations.txt"
    )

    tamis_keys.rename(
        columns={"Parm Code": "Parameter Cd", "Name": "Parameter Name"}, inplace=True
    )
    tamis_units.rename(
        columns={
            "Code": "Unit Cd",
            "Description": "Unit Description",
            "Abbr": "Unit Abbr",
            "Type": "Unit Type",
        },
        inplace=True,
    )
    tamis_site_info.rename(columns={"CAMS": "Site ID"}, inplace=True)
    tamis_site_info = tamis_site_info[["Site ID", "Site Name"]]
    tamis_site_info["Site ID"] = tamis_site_info["Site ID"].str.split(
        ","
    )  # Some sites have more than one site ID - this takes care of that
    tamis_site_info = tamis_site_info.explode("Site ID")

    tamis_site_info["Site ID"] = tamis_site_info["Site ID"].astype(int)

    tamis_sample_durations.rename(
        columns={"Code": "Dur Cd", "Name": "Sample Duration"}, inplace=True
    )

    tamis_keys.to_csv(Path(params).with_suffix(".csv"), index=False)
    tamis_units.to_csv(Path(units).with_suffix(".csv"), index=False)
    tamis_site_info.to_csv(Path(site_info).with_suffix(".csv"), index=False)
    tamis_sample_durations.to_csv(
        Path(sample_durations).with_suffix(".csv"), index=False
    )


if __name__ == "__main__":
    convert_ref_files_to_csv()


# %%
