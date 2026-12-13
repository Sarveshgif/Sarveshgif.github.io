/**
 * ALL PROJECT CONTENT LIVES HERE.
 *
 * Edit an entry, save, and the homepage, the /projects/ list and the
 * project's own page (/projects/<slug>/) all update.
 *
 * status:
 *   'placeholder'  – text still to be written by you (shows a "Placeholder" tag)
 *   'planned'      – not started yet (shows "Planned")
 *   'in-progress'  – being built (shows "In progress")
 *   'shipped'      – done (no tag)
 *
 * section:
 *   'selected' – shown as a card under "Selected work" on the homepage
 *   'building' – shown in the "Building now" list on the homepage
 *
 * Screenshots: put the image in public/projects/ and set
 *   image: { src: '/projects/my-shot.png', alt: 'What the image shows' }
 *
 * Metrics: only add numbers you measured yourself. Empty = nothing shown.
 *   metrics: [{ label: 'p99 latency', value: '120 ms', note: 'A100, batch 32' }]
 */

export type ProjectStatus = 'placeholder' | 'planned' | 'in-progress' | 'shipped';

export interface ProjectLink {
  label: string; // e.g. 'Code', 'Write-up', 'Demo', 'Paper'
  url: string;
}

export interface Metric {
  label: string;
  value: string;
  note?: string;
}

export interface Project {
  slug: string; // used in the URL: /projects/<slug>/
  title: string;
  summary: string; // one sentence, shown on cards
  status: ProjectStatus;
  section: 'selected' | 'building';
  tags: string[];
  period?: string; // e.g. 'Fall 2026'
  role?: string; // e.g. 'Solo project', 'Research assistant'
  problem?: string;
  approach?: string;
  deliverables?: string[]; // for planned work: what the project will produce
  metrics: Metric[];
  links: ProjectLink[];
  image?: { src: string; alt: string };
}

export const projects: Project[] = [
  // ───────────── Selected work (replace the placeholder text) ─────────────
  {
    slug: 'gpu-communication',
    title: 'GPU communication project',
    summary: 'Placeholder: one sentence on what this project does and why it matters.',
    status: 'placeholder',
    section: 'selected',
    tags: ['GPU', 'Distributed systems'],
    role: 'Placeholder: your role',
    period: 'Placeholder: dates',
    problem: 'Placeholder: the problem this work addresses.',
    approach: 'Placeholder: what you built and how it works.',
    metrics: [],
    links: [],
  },
  {
    slug: 'gamma-probe-inference',
    title: 'Gamma-probe inference research',
    summary: 'Placeholder: one sentence on the research question and approach.',
    status: 'placeholder',
    section: 'selected',
    tags: ['Research', 'ML', 'Simulation'],
    role: 'Placeholder: your role',
    period: 'Placeholder: dates',
    problem: 'Placeholder: the research problem.',
    approach: 'Placeholder: data, model and evaluation.',
    metrics: [],
    links: [],
  },
  {
    slug: 'backend-data-pipeline',
    title: 'Backend data pipeline',
    summary: 'Placeholder: one sentence on what the pipeline ingests, produces and serves.',
    status: 'placeholder',
    section: 'selected',
    tags: ['Backend', 'Data pipelines'],
    role: 'Placeholder: your role',
    period: 'Placeholder: dates',
    problem: 'Placeholder: what needed to be built.',
    approach: 'Placeholder: architecture and key design decisions.',
    metrics: [],
    links: [],
  },
  {
    slug: 'multimodal-app',
    title: 'Multimodal app',
    summary: 'Placeholder: one sentence on what the app does for its users.',
    status: 'placeholder',
    section: 'selected',
    tags: ['Multimodal', 'Application'],
    role: 'Placeholder: your role',
    period: 'Placeholder: dates',
    problem: 'Placeholder: the user problem.',
    approach: 'Placeholder: models, stack and how the pieces fit together.',
    metrics: [],
    links: [],
  },

  // ───────────── Building now (from the study curriculum) ─────────────
  {
    slug: 'llm-serving-benchmark',
    title: 'LLM serving benchmark',
    summary:
      'Serve an open model three ways (Hugging Face baseline, vLLM, and vLLM with quantization), measure throughput, latency and memory, then profile and fix one bottleneck.',
    status: 'planned',
    section: 'building',
    tags: ['Inference', 'vLLM', 'Profiling'],
    period: 'Planned',
    deliverables: [
      'Results table with real measurements: tokens/s, p50/p99 latency, GPU memory at several batch sizes',
      'Profiler trace screenshots and the fix',
      'README on when each setup wins',
    ],
    metrics: [],
    links: [],
  },
  {
    slug: 'kernel-compiler-study',
    title: 'Kernel and compiler study',
    summary:
      'A fused Triton kernel (softmax or layernorm) and a CUDA tiled matmul, benchmarked against PyTorch eager and torch.compile and explained with roofline numbers.',
    status: 'planned',
    section: 'building',
    tags: ['CUDA', 'Triton', 'Compilers'],
    period: 'Planned',
    deliverables: [
      'Kernel code with correctness tests',
      'Speedup chart across input sizes',
      'Short note on graph breaks found',
    ],
    metrics: [],
    links: [],
  },
  {
    slug: 'gpu-aware-serving',
    title: 'GPU-aware serving on Kubernetes or Ray',
    summary:
      'A model server on a local Kubernetes cluster or Ray Serve with autoscaling, tracking GPU utilization, queue time and requests per GPU-hour, comparing two scheduling or batching policies.',
    status: 'planned',
    section: 'building',
    tags: ['Kubernetes', 'Ray', 'Scheduling'],
    period: 'Planned',
    deliverables: ['Deployment manifests', 'Utilization dashboard', 'Policy comparison write-up'],
    metrics: [],
    links: [],
  },
  {
    slug: 'agent-eval-harness',
    title: 'Agent with an evaluation harness',
    summary:
      'A small tool-using agent or RAG system on a public dataset, where the main deliverable is the evaluation: a labelled test set, metrics and failure analysis.',
    status: 'planned',
    section: 'building',
    tags: ['LLM apps', 'RAG', 'Evaluation'],
    period: 'Planned',
    deliverables: [
      'Eval set of 50–100 cases',
      'Before/after table for one improvement',
      'Failure taxonomy',
    ],
    metrics: [],
    links: [],
  },
];

export const statusLabel: Record<ProjectStatus, string | null> = {
  placeholder: 'Placeholder',
  planned: 'Planned',
  'in-progress': 'In progress',
  shipped: null,
};
