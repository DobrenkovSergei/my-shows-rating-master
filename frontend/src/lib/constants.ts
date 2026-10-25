import type { Series } from './types'

export const seriesStatuses: Series['status'][] = [
	'watched',
	'watching',
	'will_watch'
]

export const seriesStatusesMap: Record<Series['status'], string> = {
	watching: 'Смотрю',
	watched: 'Посмотрел',
	will_watch: 'Буду смотреть'
}

export const seriesSortDirections = [
	'id_desc',
	'id_asc',
	'rating_asc',
	'rating_desc'
] as const

export const seriesSortDirectionsMap: Record<
	(typeof seriesSortDirections)[number],
	string
> = {
	id_asc: 'Сначала старые',
	id_desc: 'Сначала новые',
	rating_desc: 'Сначала с хорошим рейтингом',
	rating_asc: 'Сначала с плохим рейтингом'
}

export const seriesRatingRanges = ['lt_4', 'gt4_lt8', 'gt8', 'null'] as const

export const seriesRatingRangesMap: Record<
	(typeof seriesRatingRanges)[number],
	string
> = {
	lt_4: 'Плохой',
	gt4_lt8: 'Средний',
	gt8: 'Хороший',
	null: 'Без оценки'
}
