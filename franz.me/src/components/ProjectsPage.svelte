<script>
	import {recentProjects} from './HomePage.svelte';
	import { MoveLeft } from 'lucide-svelte';
</script>

<main class="page">
	<section class="container projects-header">
		<a 
			href="/">
		<button class="back-btn"><MoveLeft class="back-icon"/> Back to home screen </button>
		</a>
		<h2>All Projects</h2>
	</section>

	<section class="container projects-grid">
		{#each recentProjects as project}
			<article class="project-card">
				<h2>{project.title}</h2>
				<p>{project.description}</p>
			</article>
		{/each}
	</section>
</main>

<style>
	.projects-header {
		gap: 0.8rem;
		margin-bottom: 2rem;
	}

	.projects-header h2 {
		margin-top: 2rem;
	}

	.back-btn {
		border: 0px solid transparent;
	}

	.projects-grid {
		display: grid;
		gap: 1rem;
		grid-template-columns: repeat(2, minmax(14rem, 1fr));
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
		color: var(--text-secondary);
		font-size: 0.95rem;
	}

	.back-btn {
		align-items: center;
		display: flex;
		gap: 0.5rem;
	}
</style>
