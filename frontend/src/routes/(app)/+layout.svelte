<script lang="ts">
	import CookieBanner from '$lib/components/local/cookie-banner.svelte'
	import { Toaster } from '$lib/components/ui/sonner'
	import { cn } from '$lib/utils'

	let { children } = $props()
</script>

<Toaster position="top-right" closeButton={true} richColors={true} />
<CookieBanner />

<div class={cn('mx-auto flex w-full max-w-2xl flex-col py-4 pt-14', 'px-6')}>
	{@render children()}
</div>
