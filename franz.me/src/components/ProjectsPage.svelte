<script>
	const projects = [
		{
			title: 'Project One',
			summary: 'A short summary for the first project. Replace this with real details.'
		},
		{
			title: 'Project Two',
			summary: 'A short summary for the second project. Replace this with real details.'
		},
		{
			title: 'Project Three',
			summary: 'A short summary for the third project. Replace this with real details.'
		}
	];
</script>

<main class="page">
	<section class="container projects-header">
		<p class="projects-eyebrow">Selected Work</p>
		<h1>Projects</h1>
		<p>A clean list you can style and expand however you want.</p>
	</section>

	<section class="container projects-grid" aria-label="Project list">
		{#each projects as project}
			<article class="project-card">
				<h2>{project.title}</h2>
				<p>{project.summary}</p>
			</article>
		{/each}
	</section>
</main>

<style>
	.projects-header {
		display: grid;
		gap: 0.8rem;
		margin-bottom: 2rem;
	}

	.projects-eyebrow {
		font-size: 0.82rem;
		letter-spacing: 0.12em;
		text-transform: uppercase;
		color: var(--muted);
	}

	.projects-header h1 {
		font-size: clamp(1.8rem, 3vw, 3rem);
	}

	.projects-header p {
		color: var(--muted);
	}

	.projects-grid {
		display: grid;
		gap: 1rem;
		grid-template-columns: repeat(auto-fit, minmax(14rem, 1fr));
	}

	.project-card {
		background: var(--surface);
		border: 1px solid var(--border);
		border-radius: 0.8rem;
		padding: 1rem;
		display: grid;
		gap: 0.6rem;
	}

	.project-card h2 {
		font-size: 1.2rem;
	}

	.project-card p {
		color: var(--muted);
		font-size: 0.95rem;
	}
</style>
