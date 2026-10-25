import { apiClient } from '$lib/api_client'
import { paramsSchema } from '$lib/params'
import type { PageLoad } from './$types'
import { error, redirect } from '@sveltejs/kit'
import { validateSearchParams } from 'runed/kit'

export const ssr = false

export const load: PageLoad = async ({ url, fetch }) => {
	const { searchParams } = validateSearchParams(url, paramsSchema)

	const query: { [key: string]: string } = {}
	for (const [key, value] of searchParams.entries()) {
		if (key === 'status' && value === '') continue
		if (key === 'rating_range' && value === '') continue
		if (key === 'sort' && value === '') continue
		if (key === 'page') {
			if (value !== '') query[key] = (parseInt(value) - 1).toString()
			continue
		}

		query[key] = value
	}

	const {
		data,
		error: requestError,
		response
	} = await apiClient.GET('/api/v1/series', {
		params: { query },
		fetch
	})
	if (requestError) error(500)

	if (query.page) {
		const totalPages = parseInt(response.headers.get('x-total-pages')!)
		const lastPage = totalPages > 0 ? totalPages : 1
		const page = parseInt(query.page)
		if (page > lastPage) {
			const redirectUrl = new URL(url)
			redirectUrl.searchParams.set('page', lastPage.toString())
			console.log(redirectUrl.toString())
			redirect(302, redirectUrl)
		}
	}

	return {
		seriesList: data,
		totalCount: parseInt(response.headers.get('x-total-count')!)
	}
}
