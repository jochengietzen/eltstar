import polars as pl
from eltstar_engine_polars.engine import PolarsEngine

from eltstar.testing.faker_manager import FakerManager
from eltstar_faker_example.models.my_faker_models import dimension_1, dimension_2, fact

if __name__ == "__main__":
    pl.Config.set_fmt_str_lengths(100)
    print(dimension_1.columns.get_schema())
    fm = FakerManager()
    dim_1_df = fm.generate(table=dimension_1, engine=PolarsEngine(), n_values=8)
    dim_2_df = fm.generate(table=dimension_2, engine=PolarsEngine(), n_values=5)
    fact_df = fm.generate(table=fact, engine=PolarsEngine(), n_values=5)

    print(fm.primary_key_generation_registry)
    print(fm.non_primary_key_generation_registry)

    print(dim_1_df.data_frame)
    print(dim_2_df.data_frame)
    print(fact_df.data_frame)
