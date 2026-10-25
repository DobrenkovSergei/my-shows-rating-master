<script lang="ts">
	import { goto } from '$app/navigation'
	import { apiClient } from '$lib/api_client'
	import LinkBack from '$lib/components/local/link-back.svelte'
	import SeriesBadges from '$lib/components/local/series-badges.svelte'
	import SeriesPhoto from '$lib/components/local/series-photo.svelte'
	import * as AlertDialog from '$lib/components/ui/alert-dialog'
	import { Button, buttonVariants } from '$lib/components/ui/button'
	import * as DropdownMenu from '$lib/components/ui/dropdown-menu'
	import { useParams } from '$lib/params'
	import { cn } from '$lib/utils'
	import Ellipsis from '@lucide/svelte/icons/ellipsis'
	import SquarePen from '@lucide/svelte/icons/square-pen'
	import Trash from '@lucide/svelte/icons/trash'
	import { toast } from 'svelte-sonner'
	import { defaults, superForm } from 'sveltekit-superforms'
	import { valibot } from 'sveltekit-superforms/adapters'
	import * as v from 'valibot'

	let { data } = $props()

	const deleteSeriesSchema = v.object({})

	const form = superForm(defaults(valibot(deleteSeriesSchema)), {
		SPA: true,
		validators: valibot(deleteSeriesSchema),
		async onUpdate({ form }) {
			if (!form.valid) return

			const result = await apiClient.DELETE('/api/v1/series/{id}', {
				params: { path: { id: data.series.id } }
			})

			if (result.error) {
				console.error(`Ошибка сервера. Посмотри запрос во вкладке Network`)
				toast.error(`Ошибка при удалении сериала`)
				return
			}

			toast.success('Сериал удалён')
			await goto(`/?${params.toURLSearchParams()}`, { invalidateAll: true })
		},
		invalidateAll: false,
		resetForm: false
	})

	const { enhance } = form

	const params = useParams()
</script>

<svelte:head>
	<title>Сериал «{data.series.name}»</title>
</svelte:head>

<LinkBack href="/" />

<div class="flex w-full gap-6">
	<SeriesPhoto series={data.series} class="h-fit w-36" />

	<div class="flex w-full flex-col gap-6 overflow-hidden">
		<div class="flex flex-col gap-3">
			<div class="relative flex items-start">
				<h1 class="heading-2 my-[3px] max-w-full pr-12 wrap-break-word">
					{data.series.name}
				</h1>

				<AlertDialog.Root>
					<AlertDialog.Trigger>
						{#snippet child({ props })}
							<DropdownMenu.Root>
								<DropdownMenu.Trigger class="absolute top-0 right-0">
									{#snippet child({ props })}
										<Button {...props} variant="ghost">
											<Ellipsis />
										</Button>
									{/snippet}
								</DropdownMenu.Trigger>
								<DropdownMenu.Content>
									<DropdownMenu.Group>
										<a
											href="/{data.series.id}/edit?{params.toURLSearchParams()}"
											class="flex gap-2"
										>
											<DropdownMenu.Item class="cursor-pointer">
												<SquarePen />
												Редактировать
											</DropdownMenu.Item>
										</a>
										<DropdownMenu.Separator />

										<DropdownMenu.Item
											{...props}
											variant="destructive"
											class="cursor-pointer"
										>
											<Trash />
											Удалить
										</DropdownMenu.Item>
									</DropdownMenu.Group>
								</DropdownMenu.Content>
							</DropdownMenu.Root>
						{/snippet}
					</AlertDialog.Trigger>

					<AlertDialog.Content>
						<AlertDialog.Header>
							<AlertDialog.Title>Удалить сериал?</AlertDialog.Title>
							<AlertDialog.Description>
								Сериал исчезнет из твоего списка. Вернуть его будет нельзя.
							</AlertDialog.Description>
						</AlertDialog.Header>
						<AlertDialog.Footer>
							<AlertDialog.Cancel class="cursor-pointer"
								>Отменить</AlertDialog.Cancel
							>
							<form method="post" use:enhance>
								<AlertDialog.Action
									type="submit"
									class={cn(
										buttonVariants({ variant: 'destructive' }),
										'w-full cursor-pointer'
									)}
								>
									<Trash />
									Удалить
								</AlertDialog.Action>
							</form>
						</AlertDialog.Footer>
					</AlertDialog.Content>
				</AlertDialog.Root>
			</div>

			<div class="flex gap-2">
				<SeriesBadges series={data.series} />
			</div>
		</div>

		<p class="text-sm leading-normal text-muted-foreground">
			{data.series.review || 'Отзыв не добавлен'}
		</p>
	</div>
</div>
