import { seriesStatuses } from '$lib/constants'
import * as v from 'valibot'

const errors = {
	required: 'Обязательное поле',
	maxLength: 'Слишком длинное значение'
}

export const addSeriesSchema = v.object({
	name: v.pipe(
		v.string(),
		v.trim(),
		v.nonEmpty(errors.required),
		v.maxLength(255, errors.maxLength)
	),
	photo: v.union([
		v.pipe(v.string(), v.url('Введи правильную ссылку')),
		v.pipe(
			v.nullish(v.pipe(v.string(), v.maxLength(0))),
			v.transform((input) => (input === '' ? undefined : input))
		)
	]),
	rating: v.pipe(v.number(), v.integer(), v.minValue(0), v.maxValue(10)),
	status: v.picklist(seriesStatuses),
	review: v.optional(
		v.pipe(v.string(), v.trim(), v.maxLength(4095, errors.maxLength))
	)
})
