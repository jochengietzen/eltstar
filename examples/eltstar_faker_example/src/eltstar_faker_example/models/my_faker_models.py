from typing import Any

from eltstar_engine_polars.engine import PolarsEngine
from faker import Faker

from eltstar.config import EnvironmentConfig, EnvironmentConfigType, RuntimeConfig, RuntimeConfigType
from eltstar.engines.base import EngineType
from eltstar.models.base import (
    StringType,
)
from eltstar.models.column import (
    Column,
    Columns,
)
from eltstar.models.data_frame_wrapper import DataFrameWrapper
from eltstar.models.generation import Generation
from eltstar.models.table import Table
from eltstar.models.table_path import TablePath
from eltstar.testing.faker_type import FakerIDType, FakerType


class MyTablePath(TablePath):
    def full_path(
        self,
        runtime_config: RuntimeConfigType,
        environment_config: EnvironmentConfigType,
        *args: Any,
        **kwargs: dict[str, Any],
    ) -> str:
        return "abc"


class MyTable(Table):
    path: MyTablePath = MyTablePath()
    engine: type[EngineType] = PolarsEngine

    def read(
        self,
        *args,
        runtime_config: RuntimeConfig,
        environment_config: EnvironmentConfig,
        **kwargs,
    ) -> DataFrameWrapper:
        return DataFrameWrapper(
            data_frame=pl.read_csv(
                *args,
                source=self.path.full_path(runtime_config=runtime_config, environment_config=environment_config),
                **kwargs,
            ),
            schema=self.get_schema(),
            engine=self.engine,
        )

    def write(
        self,
        *args,
        runtime_config: RuntimeConfig,
        environment_config: EnvironmentConfig,
        data_frame_wrapper: DataFrameWrapper,
        **kwargs,
    ) -> "YoutubeTable":
        return data_frame_wrapper.data_frame.write_csv(
            *args,
            file=self.path.full_path(runtime_config=runtime_config, environment_config=environment_config),
            **kwargs,
        )


class FakerNameType(FakerType):
    def __call__(self, *, faker_: Faker, **kwds: Any) -> Any:
        return faker_.name()


dim1idcol = Column(
    name="id",
    data_type=StringType(),
    is_primary_key=True,
    generation=Generation(
        faker_type=FakerIDType(generation_id="dim1idcol", reuse_percentage_min=1, reuse_percentage_max=1)
    ),
)
dim1idref = Column(
    name="dim1ref",
    data_type=StringType(),
    generation=Generation(
        faker_type=FakerIDType(generation_id="dim1idcol", reuse_percentage_min=1, reuse_percentage_max=1)
    ),
)

name_column = Column(
    name="name",
    data_type=StringType(),
    generation=Generation(faker_type=FakerNameType(generation_id="dim1_name")),
)

dimension_1 = MyTable(
    columns=Columns(
        root=dict(
            id=dim1idcol,
            name=name_column,
        )
    ),
    description="dimension_table",
)
# --8<-- [end:tech-channels]
### aigen_end

dim2idcol = Column(
    name="id",
    data_type=StringType(),
    is_primary_key=True,
    generation=Generation(
        faker_type=FakerIDType(generation_id="dim2idcol", reuse_percentage_min=1, reuse_percentage_max=1)
    ),
)

dim2idref = Column(
    name="dim2ref",
    data_type=StringType(),
    generation=Generation(
        faker_type=FakerIDType(generation_id="dim2idcol", reuse_percentage_min=1, reuse_percentage_max=1)
    ),
)
dimension_2 = MyTable(
    columns=Columns(
        root=dict(
            id=dim2idcol,
            dim_1_ref=dim1idref,
            name=name_column,
        )
    ),
    description="dimension_table_2",
)
fact = MyTable(
    columns=Columns(
        root=dict(
            dim_1_ref=dim1idref,
            dim_2_ref=dim2idref,
        )
    ),
    description="dimension_table_2",
)


if __name__ == "__main__":
    print(dimension_1.columns.get_schema())
    print(dimension_2.columns.get_schema())
    print(fact.columns.get_schema())
