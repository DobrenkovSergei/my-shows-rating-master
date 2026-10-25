<script>
	import { page } from '$app/state'
	import { Button } from '$lib/components/ui/button'
</script>

<svelte:head>
	<title>Ошибка</title>
</svelte:head>

<div class="mx-auto my-auto flex w-[480px] flex-col items-center gap-5 p-8">
	<div class="flex flex-col gap-2">
		<h1 class="text-center text-5xl font-semibold">{page.status}</h1>
		<span class="text-center text-muted-foreground">
			{#if page.status === 404}
				Упс! Похоже, такой страницы не существует, или адрес введён неверно 😔
			{:else}
				Что-то пошло не так ... 😔
				<br />
				Попробуй обновить страницу
			{/if}
		</span>
	</div>

	<Button href="/" class="w-fit">На главную</Button>
</div>
