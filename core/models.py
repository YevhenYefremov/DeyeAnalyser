from dataclasses import dataclass

import pandas as pd


@dataclass
class InverterData:

    name: str

    dataframe: pd.DataFrame
