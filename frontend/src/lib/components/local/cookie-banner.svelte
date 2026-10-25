<script lang="ts">
	import { Button } from '$lib/components/ui/button'
	import * as Card from '$lib/components/ui/card'
	import { cn } from '$lib/utils'
	import { PersistedState } from 'runed'

	const cookieConsent = new PersistedState<undefined | 'accepted'>(
		'cookieConsent',
		undefined
	)

	let bannerState = $state<'hidden' | 'slidingIn' | 'displayed' | 'slidingOut'>(
		'hidden'
	)

	$effect(() => {
		if (cookieConsent.current) return

		setTimeout(() => {
			bannerState = 'slidingIn'
			setTimeout(() => (bannerState = 'displayed'), 700)
		}, 3000)
	})

	function closeBanner() {
		bannerState = 'slidingOut'
		setTimeout(() => {
			bannerState = 'hidden'
		}, 650)
	}
</script>

{#if bannerState !== 'hidden'}
	<Card.Root
		class={cn(
			'fixed bottom-8 left-1/2 z-50 w-2xl -translate-x-1/2',
			'p-3',
			'animate-in duration-700 ease-out slide-in-from-bottom-[200%]',
			bannerState === 'slidingOut' &&
				'animate-out duration-700 ease-out slide-out-to-bottom-[200%]'
		)}
	>
		<Card.Content class="flex w-full items-center gap-6 p-0">
			<span class="paragraph-small-regular"
				>Мы используем файлы cookie, чтобы ты мог с комфортом пользоваться нашим
				сайтом.</span
			>

			<Button
				onclick={() => {
					cookieConsent.current = 'accepted'
					closeBanner()
				}}
				class="w-fit cursor-pointer">Окей</Button
			>
		</Card.Content>
	</Card.Root>
{/if}
