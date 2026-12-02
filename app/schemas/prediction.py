"""Esquemas de la solicitud (features de una vivienda) y de la respuesta (SalePrice)."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class HouseFeatures(BaseModel):
    """Una vivienda con las 79 columnas crudas del dataset de Kaggle (sin Id ni SalePrice).

    Todas son opcionales y aceptan null: el pipeline usa solo las 30 de MODEL_FEATURES e
    imputa sus faltantes. Los nombres son los del CSV original; las columnas que empiezan
    con dígito (1stFlrSF, 2ndFlrSF, 3SsnPorch) se reciben con ese nombre vía alias.
    """

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "MSSubClass": 20,
                "MSZoning": "RH",
                "LotFrontage": 80.0,
                "LotArea": 11622,
                "Street": "Pave",
                "Alley": None,
                "LotShape": "Reg",
                "LandContour": "Lvl",
                "Utilities": "AllPub",
                "LotConfig": "Inside",
                "LandSlope": "Gtl",
                "Neighborhood": "NAmes",
                "Condition1": "Feedr",
                "Condition2": "Norm",
                "BldgType": "1Fam",
                "HouseStyle": "1Story",
                "OverallQual": 5,
                "OverallCond": 6,
                "YearBuilt": 1961,
                "YearRemodAdd": 1961,
                "RoofStyle": "Gable",
                "RoofMatl": "CompShg",
                "Exterior1st": "VinylSd",
                "Exterior2nd": "VinylSd",
                "MasVnrType": None,
                "MasVnrArea": 0.0,
                "ExterQual": "TA",
                "ExterCond": "TA",
                "Foundation": "CBlock",
                "BsmtQual": "TA",
                "BsmtCond": "TA",
                "BsmtExposure": "No",
                "BsmtFinType1": "Rec",
                "BsmtFinSF1": 468,
                "BsmtFinType2": "LwQ",
                "BsmtFinSF2": 144,
                "BsmtUnfSF": 270,
                "TotalBsmtSF": 882,
                "Heating": "GasA",
                "HeatingQC": "TA",
                "CentralAir": "Y",
                "Electrical": "SBrkr",
                "1stFlrSF": 896,
                "2ndFlrSF": 0,
                "LowQualFinSF": 0,
                "GrLivArea": 896,
                "BsmtFullBath": 0,
                "BsmtHalfBath": 0,
                "FullBath": 1,
                "HalfBath": 0,
                "BedroomAbvGr": 2,
                "KitchenAbvGr": 1,
                "KitchenQual": "TA",
                "TotRmsAbvGrd": 5,
                "Functional": "Typ",
                "Fireplaces": 0,
                "FireplaceQu": None,
                "GarageType": "Attchd",
                "GarageYrBlt": 1961,
                "GarageFinish": "Unf",
                "GarageCars": 1,
                "GarageArea": 730,
                "GarageQual": "TA",
                "GarageCond": "TA",
                "PavedDrive": "Y",
                "WoodDeckSF": 140,
                "OpenPorchSF": 0,
                "EnclosedPorch": 0,
                "3SsnPorch": 0,
                "ScreenPorch": 120,
                "PoolArea": 0,
                "PoolQC": None,
                "Fence": "MnPrv",
                "MiscFeature": None,
                "MiscVal": 0,
                "MoSold": 6,
                "YrSold": 2010,
                "SaleType": "WD",
                "SaleCondition": "Normal"
            }
        }
    )

    MSSubClass: int | None = Field(None, description="Identifies the type of dwelling involved in the sale.")
    MSZoning: str | None = Field(None, description="Identifies the general zoning classification of the sale.")
    LotFrontage: float | None = Field(None, description="Linear feet of street connected to property")
    LotArea: int | None = Field(None, description="Lot size in square feet")
    Street: str | None = Field(None, description="Type of road access to property")
    Alley: str | None = Field(None, description="Type of alley access to property")
    LotShape: str | None = Field(None, description="General shape of property")
    LandContour: str | None = Field(None, description="Flatness of the property")
    Utilities: str | None = Field(None, description="Type of utilities available")
    LotConfig: str | None = Field(None, description="Lot configuration")
    LandSlope: str | None = Field(None, description="Slope of property")
    Neighborhood: str | None = Field(None, description="Physical locations within Ames city limits")
    Condition1: str | None = Field(None, description="Proximity to various conditions")
    Condition2: str | None = Field(None, description="Proximity to various conditions (if more than one is present)")
    BldgType: str | None = Field(None, description="Type of dwelling")
    HouseStyle: str | None = Field(None, description="Style of dwelling")
    OverallQual: int | None = Field(None, description="Rates the overall material and finish of the house")
    OverallCond: int | None = Field(None, description="Rates the overall condition of the house")
    YearBuilt: int | None = Field(None, description="Original construction date")
    YearRemodAdd: int | None = Field(None, description="Remodel date (same as construction date if no remodeling or additions)")
    RoofStyle: str | None = Field(None, description="Type of roof")
    RoofMatl: str | None = Field(None, description="Roof material")
    Exterior1st: str | None = Field(None, description="Exterior covering on house")
    Exterior2nd: str | None = Field(None, description="Exterior covering on house (if more than one material)")
    MasVnrType: str | None = Field(None, description="Masonry veneer type")
    MasVnrArea: float | None = Field(None, description="Masonry veneer area in square feet")
    ExterQual: str | None = Field(None, description="Evaluates the quality of the material on the exterior")
    ExterCond: str | None = Field(None, description="Evaluates the present condition of the material on the exterior")
    Foundation: str | None = Field(None, description="Type of foundation")
    BsmtQual: str | None = Field(None, description="Evaluates the height of the basement")
    BsmtCond: str | None = Field(None, description="Evaluates the general condition of the basement")
    BsmtExposure: str | None = Field(None, description="Refers to walkout or garden level walls")
    BsmtFinType1: str | None = Field(None, description="Rating of basement finished area")
    BsmtFinSF1: int | None = Field(None, description="Type 1 finished square feet")
    BsmtFinType2: str | None = Field(None, description="Rating of basement finished area (if multiple types)")
    BsmtFinSF2: int | None = Field(None, description="Type 2 finished square feet")
    BsmtUnfSF: int | None = Field(None, description="Unfinished square feet of basement area")
    TotalBsmtSF: int | None = Field(None, description="Total square feet of basement area")
    Heating: str | None = Field(None, description="Type of heating")
    HeatingQC: str | None = Field(None, description="Heating quality and condition")
    CentralAir: str | None = Field(None, description="Central air conditioning")
    Electrical: str | None = Field(None, description="Electrical system")
    FirstFlrSF: int | None = Field(None, alias="1stFlrSF", description="First Floor square feet")
    SecondFlrSF: int | None = Field(None, alias="2ndFlrSF", description="Second floor square feet")
    LowQualFinSF: int | None = Field(None, description="Low quality finished square feet (all floors)")
    GrLivArea: int | None = Field(None, description="Above grade (ground) living area square feet")
    BsmtFullBath: int | None = Field(None, description="Basement full bathrooms")
    BsmtHalfBath: int | None = Field(None, description="Basement half bathrooms")
    FullBath: int | None = Field(None, description="Full bathrooms above grade")
    HalfBath: int | None = Field(None, description="Half baths above grade")
    BedroomAbvGr: int | None = Field(None, description="Bedrooms above grade (does NOT include basement bedrooms)")
    KitchenAbvGr: int | None = Field(None, description="Kitchens above grade")
    KitchenQual: str | None = Field(None, description="Kitchen quality")
    TotRmsAbvGrd: int | None = Field(None, description="Total rooms above grade (does not include bathrooms)")
    Functional: str | None = Field(None, description="Home functionality (Assume typical unless deductions are warranted)")
    Fireplaces: int | None = Field(None, description="Number of fireplaces")
    FireplaceQu: str | None = Field(None, description="Fireplace quality")
    GarageType: str | None = Field(None, description="Garage location")
    GarageYrBlt: int | None = Field(None, description="Year garage was built")
    GarageFinish: str | None = Field(None, description="Interior finish of the garage")
    GarageCars: int | None = Field(None, description="Size of garage in car capacity")
    GarageArea: int | None = Field(None, description="Size of garage in square feet")
    GarageQual: str | None = Field(None, description="Garage quality")
    GarageCond: str | None = Field(None, description="Garage condition")
    PavedDrive: str | None = Field(None, description="Paved driveway")
    WoodDeckSF: int | None = Field(None, description="Wood deck area in square feet")
    OpenPorchSF: int | None = Field(None, description="Open porch area in square feet")
    EnclosedPorch: int | None = Field(None, description="Enclosed porch area in square feet")
    ThreeSsnPorch: int | None = Field(None, alias="3SsnPorch", description="Three season porch area in square feet")
    ScreenPorch: int | None = Field(None, description="Screen porch area in square feet")
    PoolArea: int | None = Field(None, description="Pool area in square feet")
    PoolQC: str | None = Field(None, description="Pool quality")
    Fence: str | None = Field(None, description="Fence quality")
    MiscFeature: str | None = Field(None, description="Miscellaneous feature not covered in other categories")
    MiscVal: int | None = Field(None, description="$Value of miscellaneous feature")
    MoSold: int | None = Field(None, description="Month Sold (MM)")
    YrSold: int | None = Field(None, description="Year Sold (YYYY)")
    SaleType: str | None = Field(None, description="Type of sale")
    SaleCondition: str | None = Field(None, description="Condition of sale")


class PredictionResponse(BaseModel):
    """Predicción de SalePrice en dólares y momento en que se solicitó (UTC)."""

    prediccion: float = Field(..., description="SalePrice estimado en dólares")
    timestamp: datetime = Field(..., description="Fecha y hora (UTC) en que se recibió la solicitud")


class RowPrediction(BaseModel):
    """Predicción de una fila dentro de una solicitud múltiple, identificada con un UUID."""

    uuid: UUID = Field(..., description="Identificador único generado para esta predicción")
    prediccion: float = Field(..., description="SalePrice estimado en dólares")
    timestamp: datetime = Field(..., description="Fecha y hora (UTC) en que se recibió la solicitud")
