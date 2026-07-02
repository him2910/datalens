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
            "memory_kb":round(self.df.memory_usage(deep=True).sum()/1024, 2),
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

    
