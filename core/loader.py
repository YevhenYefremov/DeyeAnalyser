from pathlib import Path

import pandas as pd

from core.models import InverterData
from core.logger import logger


def load_excel(file: Path) -> InverterData:

    logger.info(f"Loading {file.name}")

    df = pd.read_excel(file)

    logger.info(f"Rows: {len(df)}")

    logger.info(f"Columns: {len(df.columns)}")

    return InverterData(
        name=file.stem,
        dataframe=df
    )
