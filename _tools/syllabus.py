# Master syllabus: folder -> (title, exam, [(section, [(slug, title)])])
S = {}

S["01-Maths-Paper-I"] = ("Mathematics Optional – Paper I", "Mains Optional", [
 ("A. Linear Algebra", [
  ("01-vector-spaces", "Vector spaces over R and C, subspaces"),
  ("02-basis-dimension", "Linear dependence, basis, dimension"),
  ("03-linear-transformations", "Linear transformations, rank–nullity, matrix representation"),
  ("04-matrices-linear-systems", "Matrix algebra, rank, determinants, systems of linear equations"),
  ("05-eigenvalues-cayley-hamilton", "Eigenvalues, eigenvectors, Cayley–Hamilton theorem"),
  ("06-canonical-forms", "Change of basis, diagonal, triangular and Jordan forms"),
  ("07-special-matrices", "Symmetric, Hermitian, orthogonal, unitary matrices and their eigenvalues"),
 ]),
 ("B. Calculus", [
  ("08-limits-continuity-differentiability", "Real numbers, limits, continuity, differentiability, MVT, Taylor"),
  ("09-indeterminate-maxima-minima", "Indeterminate forms, maxima and minima"),
  ("10-asymptotes-curve-tracing", "Asymptotes, curvature, singular points, curve tracing"),
  ("11-several-variables", "Functions of several variables: partial derivatives, Euler, Jacobian, Lagrange multipliers"),
  ("12-riemann-integration", "Riemann integration, improper integrals, Beta and Gamma"),
  ("13-multiple-integrals-applications", "Double/triple integrals, areas, volumes, surface area, centre of mass"),
 ]),
 ("C. Analytic Geometry", [
  ("14-coordinates-plane-line", "3-D coordinates, plane, straight line, shortest distance"),
  ("15-sphere-cone-cylinder", "Sphere, cone, cylinder"),
  ("16-conicoids", "Central conicoids, paraboloids, tangent planes, generators, confocals"),
 ]),
 ("D. Ordinary Differential Equations", [
  ("17-first-order-first-degree", "First order, first degree equations, integrating factors"),
  ("18-orthogonal-trajectories-clairaut", "Orthogonal trajectories, higher degree, Clairaut, singular solutions"),
  ("19-linear-constant-coefficients", "Second-order linear ODE with constant coefficients"),
  ("20-variable-coefficients", "Variable coefficients, Cauchy–Euler, variation of parameters, known solution"),
  ("21-laplace-transforms", "Laplace and inverse Laplace transforms, IVPs"),
 ]),
 ("E. Dynamics and Statics", [
  ("22-rectilinear-motion-shm", "Rectilinear motion, simple harmonic motion"),
  ("23-resisting-medium-varying-mass", "Motion in resisting medium, varying mass, tangential/normal acceleration"),
  ("24-central-forces-planetary-motion", "Central forces, planetary motion, Kepler's laws"),
  ("25-statics-equilibrium", "Equilibrium, friction, catenary, virtual work, stability, 3-D forces"),
 ]),
 ("F. Vector Analysis", [
  ("26-vector-algebra-differentiation", "Vector algebra, triple products, differentiation of vectors"),
  ("27-gradient-divergence-curl", "Gradient, divergence, curl, curvilinear coordinates, identities"),
  ("28-integral-theorems", "Line/surface/volume integrals, Green, Gauss, Stokes"),
  ("29-space-curves-frenet-serret", "Space curves, Frenet–Serret formulae"),
 ]),
])

S["02-Maths-Paper-II"] = ("Mathematics Optional – Paper II", "Mains Optional", [
 ("A. Algebra", [
  ("01-groups-subgroups-cosets", "Groups, subgroups, cyclic groups, cosets, Lagrange"),
  ("02-normal-subgroups-homomorphisms", "Normal subgroups, quotient groups, homomorphism, isomorphism theorems"),
  ("03-permutation-groups-sylow", "Permutation groups, Cayley, class equation, Sylow theorems"),
  ("04-rings-ideals", "Rings, ideals, quotient rings, homomorphisms"),
  ("05-integral-domains-ufd-pid-ed", "Integral domains, UFD, PID, Euclidean domains, polynomial rings"),
  ("06-fields-extensions", "Fields, field extensions, finite fields"),
 ]),
 ("B. Real Analysis", [
  ("07-real-number-system", "Real number system, countability, bounds, completeness"),
  ("08-sequences-series", "Sequences, Cauchy criterion, series and convergence tests"),
  ("09-continuity-differentiability-real", "Continuity, uniform continuity, differentiability, mean value theorems"),
  ("10-riemann-stieltjes", "Riemann and Riemann–Stieltjes integrals"),
  ("11-uniform-convergence-power-fourier", "Uniform convergence, power series, Fourier series"),
  ("12-several-variables-implicit-inverse", "Several variables, implicit and inverse function theorems"),
  ("13-metric-spaces", "Metric spaces: compactness, connectedness, completeness"),
 ]),
 ("C. Complex Analysis", [
  ("14-analytic-functions-cr", "Analytic functions, Cauchy–Riemann, harmonic functions"),
  ("15-complex-integration", "Contour integration, Cauchy theorem and integral formula, Liouville"),
  ("16-series-singularities", "Taylor and Laurent series, singularities, zeros"),
  ("17-residues-contour-integrals", "Residue theorem, evaluation of real integrals"),
  ("18-conformal-mapping", "Conformal mapping, Möbius transformations"),
 ]),
 ("D. Linear Programming", [
  ("19-lpp-graphical-simplex", "LPP formulation, graphical method, simplex, big-M, two-phase"),
  ("20-duality", "Duality, dual simplex, sensitivity"),
  ("21-transportation-assignment-tsp", "Transportation, assignment, travelling salesman"),
 ]),
 ("E. Partial Differential Equations", [
  ("22-pde-first-order", "Formation, Lagrange, Pfaffian, Charpit, Cauchy problem"),
  ("23-pde-second-order-classification", "Second-order PDE: classification, canonical forms"),
  ("24-wave-heat-laplace", "Wave, heat and Laplace equations, separation of variables"),
 ]),
 ("F. Numerical Analysis and Computer Programming", [
  ("25-roots-interpolation", "Roots of equations, finite differences, interpolation"),
  ("26-numerical-integration-ode", "Numerical integration, numerical solution of ODEs, linear systems"),
  ("27-number-systems-boolean-algorithms", "Binary/octal/hex, Boolean algebra, logic gates, flowcharts, algorithms"),
 ]),
 ("G. Mechanics and Fluid Dynamics", [
  ("28-generalized-coordinates-lagrange", "Generalized coordinates, constraints, Lagrange's equations"),
  ("29-hamilton-rigid-body", "Hamilton's equations, moments of inertia, rigid body motion"),
  ("30-fluid-kinematics-euler-bernoulli", "Fluid kinematics, continuity, Euler's equation, Bernoulli"),
  ("31-potential-flow-vortex", "Potential flow, sources, sinks, doublets, vortex motion"),
  ("32-viscous-flow-navier-stokes", "Viscous flow, Navier–Stokes, boundary layer basics"),
 ]),
])

S["03-Tamil-Paper-A"] = ("தமிழ் – தாள் A (Qualifying)", "Mains Paper A", [
 ("பகுதி 1: கட்டுரை", [
  ("01-katturai-ezhuthum-murai", "கட்டுரை எழுதும் முறை"),
  ("02-katturai-topics", "சமூகம், பொருளாதாரம், சுற்றுச்சூழல், அறிவியல் கட்டுரைகள்"),
 ]),
 ("பகுதி 2: உரைநடை", [
  ("03-padithu-purindhu-vinaa", "பத்தி படித்து விடையளித்தல் (Comprehension)"),
  ("04-surukkam-ezhudhudhal", "சுருக்கி எழுதுதல் (Précis)"),
 ]),
 ("பகுதி 3: மொழிபெயர்ப்பு", [
  ("05-aangilam-thamizh", "ஆங்கிலம் → தமிழ் மொழிபெயர்ப்பு"),
  ("06-thamizh-aangilam", "தமிழ் → ஆங்கிலம் மொழிபெயர்ப்பு"),
 ]),
 ("பகுதி 4: இலக்கணம்", [
  ("07-ezhuthilakkanam", "எழுத்திலக்கணம்"),
  ("08-sollilakkanam", "சொல்லிலக்கணம்"),
  ("09-porulilakkanam-yaappu-ani", "பொருள், யாப்பு, அணி இலக்கணம்"),
  ("10-sol-vilakkam-marabuth-thodar", "மரபுத்தொடர், பழமொழி, சொல்வளம்"),
 ]),
 ("பகுதி 5: குறுங்கட்டுரை, கடிதம்", [
  ("11-kurunggatturai-kaditham", "குறுங்கட்டுரை, கடிதம், அறிக்கை"),
 ]),
])

S["04-English-Paper-B"] = ("English – Paper B (Qualifying)", "Mains Paper B", [
 ("Writing", [
  ("01-essay-writing", "Essay writing"),
  ("02-short-compositions", "Short compositions: letters, reports, notices"),
  ("03-precis-writing", "Précis writing"),
 ]),
 ("Comprehension and Usage", [
  ("04-reading-comprehension", "Reading comprehension"),
  ("05-grammar-usage", "Grammar and usage"),
  ("06-vocabulary-idioms", "Vocabulary, idioms, one-word substitution, synonyms/antonyms"),
 ]),
])


import syllabus_gs
syllabus_gs.add(S)
