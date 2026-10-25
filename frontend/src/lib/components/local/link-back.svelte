<script lang="ts">
	import { useParams } from '$lib/params'
	import { cn } from '$lib/utils'
	import Undo2 from '@lucide/svelte/icons/undo-2'

	let { href, class: className }: { href: string; class?: string } = $props()

	const params = useParams()
</script>

<a
	href="{href}?{params.toURLSearchParams()}"
	class={cn(
		'flex w-fit items-center gap-2 pb-6 text-muted-foreground',
		'transition-colors hover:text-foreground',
		className
	)}
>
	<Undo2 class="size-4" />
	Назад
</a>
