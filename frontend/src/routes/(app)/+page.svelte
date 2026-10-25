<script lang="ts">
	import SeriesBadges from '$lib/components/local/series-badges.svelte'
	import SeriesPhoto from '$lib/components/local/series-photo.svelte'
	import * as Avatar from '$lib/components/ui/avatar'
	import { Button } from '$lib/components/ui/button'
	import * as Pagination from '$lib/components/ui/pagination'
	import * as Select from '$lib/components/ui/select'
	import * as Tabs from '$lib/components/ui/tabs'
	import {
		seriesRatingRanges,
		seriesRatingRangesMap,
		seriesSortDirections,
		seriesSortDirectionsMap,
		seriesStatuses,

		seriesStatusesMap

	} from '$lib/constants'
	import { useParams } from '$lib/params'
	import { cn } from '$lib/utils'
	import ArrowUpDown from '@lucide/svelte/icons/arrow-up-down'
	import ChevronLeftIcon from '@lucide/svelte/icons/chevron-left'
	import ChevronRightIcon from '@lucide/svelte/icons/chevron-right'
	import Plus from '@lucide/svelte/icons/plus'
	import Star from '@lucide/svelte/icons/star'
	import { Select as SelectPrimitive } from 'bits-ui'

	let { data } = $props()

	const params = useParams()
</script>

{#snippet FilterReset()}
	<div class="paragraph-small-regular flex self-center">
		<span>Всего результатов: {data.totalCount}</span>
		{#if params.status || params.rating_range || params.sort !== 'id_asc'}
			<div
				class="mx-2 my-auto inline-block h-4 w-px shrink-0 bg-muted-foreground/70"
			></div>
			<a href="/" class="underline transition-colors hover:text-foreground"
				>Сбросить фильтры</a
			>
		{/if}
	</div>
{/snippet}

<svelte:head>
	<title>Сериалы</title>
</svelte:head>

<div class="flex flex-col gap-8">
	<div class="flex justify-between">
		<h1 class="heading-2">Сериалы</h1>

		<Button href="/add?{params.toURLSearchParams()}" class="w-fit gap-1">
			<Plus />
			Добавить новый
		</Button>
	</div>

	<div class="flex gap-4">
		<Tabs.Root
			class=""
			value={params.status}
			onValueChange={(v) => {
				params.status = v as typeof params.status
				params.page = 1
			}}
		>
			<Tabs.List class="">
				<Tabs.Trigger value="">Все</Tabs.Trigger>
				{#each seriesStatuses as status}
					<Tabs.Trigger value={status} data-test-id={status}
						>{seriesStatusesMap[status]}</Tabs.Trigger
					>
				{/each}
			</Tabs.List>
		</Tabs.Root>

		<Select.Root
			type="single"
			allowDeselect={true}
			value={params.rating_range}
			onValueChange={(v) => {
				params.rating_range = v as typeof params.rating_range
				params.page = 1
			}}
		>
			<Select.Trigger class="w-36 shrink-0">
				<span class="flex items-center gap-1">
					<Star />
					{#if params.rating_range === ''}
						Рейтинг
					{:else}
						{seriesRatingRangesMap[params.rating_range]}
					{/if}
				</span>
			</Select.Trigger>
			<Select.Content>
				{#each seriesRatingRanges as ratingRange}
					<Select.Item value={ratingRange} data-test-id={ratingRange}
						>{seriesRatingRangesMap[ratingRange]}</Select.Item
					>
				{/each}
			</Select.Content>
		</Select.Root>

		<Select.Root
			type="single"
			allowDeselect={false}
			value={params.sort}
			onValueChange={(v) => {
				params.sort = v as typeof params.sort
				params.page = 1
			}}
		>
			<SelectPrimitive.Trigger
				class={cn(
					'ml-auto shrink-0',
					'size-9 rounded-md border border-input focus-visible:border-ring focus-visible:ring-ring/50'
				)}
			>
				<ArrowUpDown class="mx-auto size-4" />
			</SelectPrimitive.Trigger>

			<Select.Content>
				{#each seriesSortDirections as sortDirection}
					<Select.Item value={sortDirection} data-test-id={sortDirection}
						>{seriesSortDirectionsMap[sortDirection]}</Select.Item
					>
				{/each}
			</Select.Content>
		</Select.Root>
	</div>

	{#if data.seriesList.length > 0}
		<div class="flex flex-col gap-6">
			{#each data.seriesList as series}
				<a
					href="/{series.id}?{params.toURLSearchParams()}"
					class={cn(
						'flex gap-6',
						'-m-3 rounded-3xl p-3 transition-colors hover:bg-accent/50',
						'animate-in duration-500 fade-in'
					)}
				>
					<SeriesPhoto {series} />

					<div class="flex flex-col gap-4 overflow-hidden wrap-break-word">
						<div class="flex flex-col gap-2">
							<span class="text-2xl leading-tight font-semibold"
								>{series.name}</span
							>

							<div class="flex gap-2">
								<SeriesBadges {series} />
							</div>
						</div>

						<p class="line-clamp-3 text-sm text-muted-foreground">
							{series.review || 'Отзыв не добавлен'}
						</p>
					</div>
				</a>

				<div class="h-px w-full bg-border last:hidden"></div>
			{/each}
		</div>

		<div class="flex flex-col gap-2">
			<Pagination.Root
				count={data.totalCount}
				perPage={5}
				siblingCount={1}
				page={params.page}
				onPageChange={(p) => {
					params.page = p
				}}
			>
				{#snippet children({ pages, currentPage })}
					<Pagination.Content>
						{#if pages.length > 0}
							<Pagination.Item>
								<Pagination.PrevButton>
									<ChevronLeftIcon class="size-4" />
									<span>Назад</span>
								</Pagination.PrevButton>
							</Pagination.Item>
						{/if}

						{#each pages as page (page.key)}
							{#if page.type === 'ellipsis'}
								<Pagination.Item>
									<Pagination.Ellipsis />
								</Pagination.Item>
							{:else}
								<Pagination.Item>
									<Pagination.Link {page} isActive={currentPage === page.value}>
										{page.value}
									</Pagination.Link>
								</Pagination.Item>
							{/if}
						{/each}

						{#if pages.length > 0}
							<Pagination.Item>
								<Pagination.NextButton>
									<span>Дальше</span>
									<ChevronRightIcon class="size-4" />
								</Pagination.NextButton>
							</Pagination.Item>
						{/if}
					</Pagination.Content>
				{/snippet}
			</Pagination.Root>

			{@render FilterReset()}
		</div>
	{:else}
		<div class="flex flex-col gap-8">
			<div
				class={cn(
					'flex flex-col items-center gap-4 rounded-xl border border-border bg-accent p-8',
					'animate-in duration-500 fade-in'
				)}
			>
				<div
					class="flex -space-x-2 *:data-[slot=avatar]:ring-2 *:data-[slot=avatar]:ring-background"
				>
					<Avatar.Root class="size-10">
						<Avatar.Image
							src="https://www.kinopoisk.ru/images/sm_film/464963.jpg"
							alt="Игра престолов"
							class="object-none"
						/>
						<Avatar.Fallback>Игра престолов</Avatar.Fallback>
					</Avatar.Root>
					<Avatar.Root class="size-10">
						<Avatar.Image
							src="https://www.kinopoisk.ru/images/sm_film/404900.jpg"
							alt="Во все тяжкие"
							class="object-none"
						/>
						<Avatar.Fallback>Во все тяжкие</Avatar.Fallback>
					</Avatar.Root>
					<Avatar.Root class="size-10">
						<Avatar.Image
							src="https://www.kinopoisk.ru/images/sm_film/325.jpg"
							alt="Крестный отец"
							class="object-none"
						/>
						<Avatar.Fallback>Крестный отец</Avatar.Fallback>
					</Avatar.Root>
				</div>

				<div class="flex flex-col gap-1">
					<span class="paragraph-medium text-center"
						>Пока тут нет сериалов 😔</span
					>
					<span class="paragraph-small-regular text-center"
						>Добавь первый сериал, чтобы начать вести свой список</span
					>
				</div>
			</div>

			{@render FilterReset()}
		</div>
	{/if}
</div>
