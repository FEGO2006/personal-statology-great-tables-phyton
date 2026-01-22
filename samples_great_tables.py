from great_tables import GT
from great_tables.data import gtcars
import pandas as pd

#Creating Your First Table
cars_subset = gtcars[['mfr', 'model', 'year', 'hp', 'mpg_c']].head(8)
table = GT(cars_subset)
table

#Adding Table Components
table = (
    GT(cars_subset)
    .tab_header(
        title="Performance Specifications",
        subtitle="Selected vehicles from 2014-2017"
    )
    .tab_source_note("Data source: gtcars dataset")
)
table

#Formatting Numeric Columns
table = (
    GT(cars_subset)
    .tab_header(title="Performance Specifications")
    .fmt_number(columns="hp", decimals=0)
    .fmt_number(columns="mpg_c", decimals=1)
    .cols_label(
        mfr="Manufacturer",
        hp="Horsepower",
        mpg_c="MPG (City)"
    )
)
table

#Applying Custom Styling
styled_table = (
    GT(cars_subset)
    .tab_header(title="Styled Performance Data")
    .fmt_number(columns=["hp", "mpg_c"], decimals=1)
    .data_color(
        columns="hp",
        palette=["lightblue", "darkblue"],
        domain=[100, 600]
    )
)
styled_table

#Complete Example with Multiple Features
final_table = (
    GT(gtcars[['mfr', 'model', 'hp', 'mpg_c', 'msrp']].head(10))
    .tab_header(
        title="Automotive Performance and Pricing",
        subtitle="Top 10 models by dataset order"
    )
    .cols_label(
        mfr="Manufacturer",
        hp="Horsepower", 
        mpg_c="City MPG",
        msrp="MSRP"
    )
    .fmt_number(columns=["hp", "mpg_c"], decimals=1)
    .fmt_currency(columns="msrp", currency="USD")
    .grand_summary_rows(
        fns={
            "Average": lambda x: x[["hp", "msrp"]].mean(),
            "Maximum": lambda x: x[["hp", "msrp"]].max()
        }
    )
    .tab_source_note("Source: gtcars dataset")
)
final_table
