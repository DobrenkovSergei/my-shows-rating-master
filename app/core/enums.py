import enum


class SeriesStatus(enum.StrEnum):
    watching = 'watching'
    watched = 'watched'
    will_watch = 'will_watch'


class SeriesSortDirection(enum.StrEnum):
    ID_ASC = 'id_asc'
    ED_DESC = 'id_desc'
    RATING_ASC = 'rating_asc'
    RATING_DESC = 'rating_desc'


class SeriesRatingRange(enum.Enum):
    LT_4 = 'lt_4'
    GT4_LT8 = 'gt4_lt8'
    GT_8 = 'gt8'
    NULL = 'null'
