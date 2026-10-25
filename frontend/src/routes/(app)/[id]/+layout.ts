import { apiClient } from '$lib/api_client'
import type { LayoutLoad } from './$types'
import { error } from '@sveltejs/kit'

export const ssr = false

export const load: LayoutLoad = async ({ params, fetch }) => {
	const {
		data: series,
		error: requestError,
		response
	} = await apiClient.GET('/api/v1/series/{id}', {
		params: { path: { id: parseInt(params.id) } },
		fetch
	})

	if (requestError) {
		if (response.status === 404) error(404)
		error(500)
	}

	return { series }
}
