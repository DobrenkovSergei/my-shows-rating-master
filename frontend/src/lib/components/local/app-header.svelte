<script lang="ts">
	import type { Snippet } from 'svelte'

	let { children }: { children: Snippet } = $props()
</script>

<h1 class="py-4 text-center text-4xl font-extrabold tracking-tight">
	{@render children()}
</h1>
