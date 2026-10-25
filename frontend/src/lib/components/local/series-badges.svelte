<script lang="ts">
	import { Badge } from '$lib/components/ui/badge'
	import { seriesStatusesMap } from '$lib/constants'
	import type { Series } from '$lib/types'

	let { series }: { series: Series } = $props()
</script>

<Badge>
	{#if series.rating}
		{series.rating}/10
	{:else}
		Без оценки
	{/if}
</Badge>
<Badge variant="secondary">{seriesStatusesMap[series.status]}</Badge>
