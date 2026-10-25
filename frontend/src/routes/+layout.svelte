<script lang="ts">
	import favicon from '$lib/assets/fav.png'
	import '../app.css'
	import ExternalLink from '@lucide/svelte/icons/external-link'

	let { children } = $props()
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
</svelte:head>

<div class="mx-auto flex min-h-dvh flex-col">
	<div class="flex w-full items-center justify-between px-6 py-3">
		<a href="/">
			<div class="flex items-center">
				<span class="text-[20px] leading-[120%] font-semibold tracking-[-0.4px]"
					>my</span
				>
				<img
					src={favicon}
					alt="my shows"
					class="-my-0.5 ml-0.5 inline size-7 shrink-0"
				/>
				<span class="text-[20px] leading-[120%] font-semibold tracking-[-0.4px]"
					>shows</span
				>
			</div>
		</a>
		<a
			href="https://buildin.ai/qa-studio/39f28680-a6a1-4824-8814-87f8c2355bf5"
			target="_blank"
			class="paragraph-small-regular flex items-center gap-1 transition-colors hover:text-foreground"
		>
			Документация <ExternalLink class="inline size-4" />
		</a>
	</div>

	{@render children()}

	<footer class="mt-auto flex h-16 items-center px-10">
		<span
			class="ml-auto inline-flex items-center text-[12px] text-muted-foreground"
			>Сделано с <svg
				width="15"
				height="16"
				viewBox="0 0 15 16"
				fill="none"
				xmlns="http://www.w3.org/2000/svg"
				class="mx-1"
			>
				<path
					d="M7.97215 13.9722C8.42885 14.0507 9.2451 13.9604 9.64673 13.7351C12.8276 11.9507 16.0088 3.64558 12.6976 2.22147C10.2407 1.16483 8.54143 4.14126 7.84014 5.83142C7.75535 6.03577 7.71295 6.13795 7.63517 6.15164C7.55739 6.16532 7.48306 6.08419 7.3344 5.92193C6.08591 4.55925 3.50624 2.26442 1.48243 4.14331C-0.656009 6.12862 3.45341 13.0768 7.97215 13.9722Z"
					stroke="#FF7733"
					stroke-width="1.28571"
					stroke-linecap="round"
				/>
			</svg>
			командой QA Studio</span
		>
	</footer>
</div>
