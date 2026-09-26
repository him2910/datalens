import logging
import pandas as pd


logger=logging.getLogger(__name__)#name is the name of the module

class DataAnalyzer:

    def __init__(self,filpath:str) -> None:
        self.filepath=filpath
        self.df=None
    
    def run(self):
        logger.info(f"Starting EDA pipeline for {self.filepath}")
        self.load_data()

        results = {
            "filepath": self.filepath,
            "overview": self._get_overview(),
            "dtypes":   self._get_dtypes(),
            "missing":  self._get_missing(),
            "stats":    self._get_statistics(),
        }

        logger.info("EDA pipeline complete.")
        return results
        


    def load_data(self) ->None:

        logger.info(f"Loading data from {self.filepath}")
        # Simulate loading data
        try:
            self.df=pd.read_csv(self.filepath)
        except FileNotFoundError:
            logger.error(f"File not found: {self.filepath}")
            raise FileNotFoundError(f"Could not find file: {self.filepath}")
        except Exception as e:
            logger.error(f"Error occurred while loading data from {self.filepath}: {e}")
            raise ValueError(f"Could not parse CSV: {e}") from e


        if self.df.empty:
             logger.warning(f"The dataset loaded from {self.filepath} is empty.")
        else:
             logger.info(f"Data loaded successfully from {self.filepath}. Shape: {self.df.shape}") 

    
    def _get_overview(self) ->dict:
        logger.info("Generating data overview")
        return {
            "rows":self.df.shape[0],
            "columns":self.df.shape[1],
            "total_cells":self.df.size,
            "memory_kb": float(round(self.df.memory_usage(deep=True).sum() / 1024, 2)),
        }
    
    def _get_dtypes(self)->list[dict]:
        logger.info("Getting data types of each column")
        return[
            {
                "column":col,
                "dtype":str(dtype)
            }
            for col,dtype in self.df.dtypes.items()
        ]
    def _get_missing(self)->dict:
        logger.info("Getting missing values")
        total_rows=len(self.df)
        return[
            {
                "column":  col,
                "count":   int(count),
                "percent": round((count / total_rows) * 100, 2),
            }
            for col,count in self.df.isnull().sum().items()
        ]
    
    def _get_statistics(self) -> str:
        logger.debug("Computing statistical summary...")
        stats = self.df.describe().T.round(3)
        return stats.to_html(classes="stats-table", border=0)