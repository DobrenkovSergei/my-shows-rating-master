<script lang="ts">
	import type { Series } from '$lib/types'
	import { cn } from '$lib/utils'
	import FileX2 from '@lucide/svelte/icons/file-x-2'
	import ImageOff from '@lucide/svelte/icons/image-off'

	let { series, class: className }: { series: Series; class?: string } =
		$props()
</script>

<div
	class={cn(
		'aspect-2/3 h-full w-24 shrink-0 overflow-hidden rounded-[12px]',
		'',
		className
	)}
>
	{#if series.photo}
		<img
			src={series.photo}
			alt={series.name}
			onerror={(e) => e.currentTarget.setAttribute('data-state', 'error')}
			class="peer data-[state=error]:hidden"
		/>
		<div
			class="grid h-full w-full place-content-center bg-muted peer-data-[state=error]:[&>svg]:flex"
		>
			<FileX2 class="hidden text-muted-foreground" />
		</div>
	{:else}
		<div class="grid h-full w-full place-content-center bg-muted">
			<ImageOff class="text-muted-foreground" />
		</div>
	{/if}
</div>
