<script lang="ts">
	import { goto, invalidateAll } from '$app/navigation'
	import { apiClient } from '$lib/api_client'
	import * as Field from '$lib/components/ui/field'
	import * as Form from '$lib/components/ui/form'
	import { Input } from '$lib/components/ui/input'
	import * as Select from '$lib/components/ui/select'
	import { Textarea } from '$lib/components/ui/textarea'
	import * as Tooltip from '$lib/components/ui/tooltip'
	import { seriesStatuses, seriesStatusesMap } from '$lib/constants'
	import { useParams } from '$lib/params'
	import type { Series } from '$lib/types'
	import { cn } from '$lib/utils'
	import { addSeriesSchema } from './schema'
	import Info from '@lucide/svelte/icons/info'
	import Star from '@lucide/svelte/icons/star'
	import { RatingGroup } from 'bits-ui'
	import { toast } from 'svelte-sonner'
	import SuperDebug, { superForm, defaults } from 'sveltekit-superforms'
	import { valibot } from 'sveltekit-superforms/adapters'

	let { series }: { series?: Series } = $props()

	const params = useParams()

	function getFormDefaults() {
		if (series) {
			const defaults = series
			if (defaults?.photo === null) defaults.photo = undefined
			if (defaults?.rating === null) defaults.rating = 0
			if (defaults?.review === null) defaults.review = undefined
			return defaults as Omit<Series, 'id'>
		}

		const defaults: Partial<Omit<Series, 'id'>> = {}
		if (params.status !== '') defaults.status = params.status
		return defaults
	}

	const action = series ? 'edit' : 'add'

	const form = superForm(
		defaults(getFormDefaults(), valibot(addSeriesSchema)),
		{
			SPA: true,
			validators: valibot(addSeriesSchema),
			async onUpdate({ form }) {
				if (!form.valid) return

				const body = structuredClone(form.data)
				if (body.photo === undefined) body.photo = null
				if (body.rating === 0) body.rating = null
				if (body.review === undefined) body.review = null

				let error
				if (series) {
					const result = await apiClient.PUT('/api/v1/series/{id}', {
						params: { path: { id: series.id } },
						body
					})
					error = result.error
					if (result.data) series = result.data
				} else {
					const result = await apiClient.POST('/api/v1/series', {
						body
					})
					error = result.error
					if (result.data) series = result.data
				}

				if (error) {
					console.error(`Ошибка сервера. Посмотри запрос во вкладке Network`)

					let message
					if (error.detail) message = error.detail as string
					else
						message = `Ошибка при ${action === 'edit' ? 'сохранении' : 'добавлении'} сериала`

					toast.error(message)
					return
				}

				toast.success(action === 'edit' ? 'Сериал сохранён' : 'Сериал добавлен')
				if (action === 'add')
					await goto(`/${series!.id}?${params.toURLSearchParams()}`, {
						invalidateAll: true
					})
				else await invalidateAll()
			},
			onError() {
				toast.error('Что-то пошло не так')
			},
			invalidateAll: false,
			resetForm: false
		}
	)

	const { enhance, form: formData } = form
</script>

{#snippet InfoTooltip(content: string)}
	<Tooltip.Provider>
		<Tooltip.Root>
			<Tooltip.Trigger><Info class="size-4 opacity-50" /></Tooltip.Trigger>
			<Tooltip.Content side="right">
				<p>{content}</p>
			</Tooltip.Content>
		</Tooltip.Root>
	</Tooltip.Provider>
{/snippet}

<form method="post" use:enhance class="flex flex-col gap-4">
	<SuperDebug data={$formData} display={false} />

	<h1 class="heading-2 pb-4 wrap-break-word">
		{action === 'add' ? 'Новый сериал' : series!.name}
	</h1>

	<Form.Field {form} name="name">
		<Form.Control>
			{#snippet children({ props })}
				<Field.Label for={props.id}>
					<span>
						Название
						<span class="text-destructive">*</span>
					</span>
					{@render InfoTooltip('Максимум 255 символов')}
				</Field.Label>
				<Input
					{...props}
					bind:value={$formData.name}
					placeholder="Введи название"
				/>
			{/snippet}
		</Form.Control>
		<Form.FieldErrors />
	</Form.Field>

	<Form.Field {form} name="photo">
		<Form.Control>
			{#snippet children({ props })}
				<Field.Label for={props.id}>Постер</Field.Label>
				<Input
					{...props}
					type="url"
					bind:value={$formData.photo}
					placeholder="Добавь ссылку на постер"
				/>
			{/snippet}
		</Form.Control>
		<Form.FieldErrors />
	</Form.Field>

	<Form.Field {form} name="status">
		<Form.Control>
			{#snippet children({ props })}
				<Field.Label for={props.id}>
					<span>
						Статус просмотра <span class="text-destructive">*</span>
					</span>
				</Field.Label>
				<Select.Root type="single" bind:value={$formData.status}>
					<Select.Trigger class="w-full">{seriesStatusesMap[$formData.status]}</Select.Trigger>
					<Select.Content>
						{#each seriesStatuses as status}
							<Select.Item value={status} data-test-id={status}
								>{seriesStatusesMap[status]}</Select.Item
							>
						{/each}
					</Select.Content>
				</Select.Root>
			{/snippet}
		</Form.Control>
		<Form.FieldErrors />
	</Form.Field>

	<Form.Field {form} name="rating">
		<Form.Control>
			{#snippet children({ props })}
				<Field.Label for={props.id}>Оценка</Field.Label>
				<RatingGroup.Root
					bind:value={$formData.rating as number | undefined}
					min={0}
					max={10}
					name="rating"
					class="flex items-center gap-1"
				>
					{#snippet children({ items })}
						{#each items as item (item.index)}
							<RatingGroup.Item
								index={item.index}
								class="group size-6 cursor-pointer text-muted-foreground transition-colors hover:text-foreground data-[state=active]:text-foreground"
							>
								<Star
									fill="var(--muted-foreground)"
									class={cn(
										'group-data-[state=active]:fill-foreground',
										'group-hover:fill-foreground'
									)}
								/>
							</RatingGroup.Item>
						{/each}

						{#if !$formData.rating}
							<span class="pl-2 text-sm text-foreground opacity-30"
								>пока нет оценки</span
							>
						{/if}
					{/snippet}
				</RatingGroup.Root>
			{/snippet}
		</Form.Control>
		<Form.FieldErrors />
	</Form.Field>

	<Form.Field {form} name="review">
		<Form.Control>
			{#snippet children({ props })}
				<Field.Label for={props.id}>
					Отзыв
					{@render InfoTooltip('Максимум 4095 символов')}
				</Field.Label>
				<Textarea
					{...props}
					placeholder="Напиши свой отзыв о сериале"
					bind:value={$formData.review}
				/>
			{/snippet}
		</Form.Control>
		<Form.FieldErrors />
	</Form.Field>

	<Form.Button class="mt-4 w-fit cursor-pointer" size="lg">
		{#if series}
			Сохранить
		{:else}
			Добавить
		{/if}
	</Form.Button>
</form>
