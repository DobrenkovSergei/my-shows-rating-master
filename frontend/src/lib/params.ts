import {
	seriesRatingRanges,
	seriesSortDirections,
	seriesStatuses
} from '$lib/constants'
import { useSearchParams } from 'runed/kit'
import * as v from 'valibot'

export const paramsSchema = v.object({
	status: v.fallback(v.picklist([...seriesStatuses, '']), ''),
	rating_range: v.fallback(v.picklist([...seriesRatingRanges, '']), ''),
	sort: v.fallback(v.picklist(seriesSortDirections), 'id_desc'),
	page: v.fallback(v.number(), 1)
})

export function useParams() {
	return useSearchParams(paramsSchema, {
		debounce: 100,
		updateURL: true
	})
}
