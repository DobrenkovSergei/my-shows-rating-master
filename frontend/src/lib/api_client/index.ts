import { PUBLIC_API_BASE_URL } from '$env/static/public'
import type { paths } from './v1'
import createClient from 'openapi-fetch'

export const apiClient = createClient<paths>({
	baseUrl: PUBLIC_API_BASE_URL
})
