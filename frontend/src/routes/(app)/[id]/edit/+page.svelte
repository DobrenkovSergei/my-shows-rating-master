<script>
	import LinkBack from '$lib/components/local/link-back.svelte'
	import SeriesForm from '$lib/components/local/series-form/series-form.svelte'

	let { data } = $props()
</script>

<svelte:head>
	<title>Сериал «{data.series.name}»</title>
</svelte:head>

<LinkBack href="/{data.series.id}" />

<SeriesForm series={data.series} />
