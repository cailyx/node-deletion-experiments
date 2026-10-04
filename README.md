# Node Deletion Experiments
Understanding a molecule (e.g., protein or RNA) often involves removing subcomponents, observing the effects, and making claims about the causal role of such subcomponents in explaining the molecule's function. (J. Woodward, L. Ross)

One question is the following:

Given some RNA, *R*, represented as a dual graph $G_R = (V, E)$ where $V$ is a set of vertices representing double-stranded secondary-structure elements and $E$ is a set of edges representing the connections between them (RNA-As-Graphs framework by the T. Schlick's group), does there exist some $v_i \in V$ such that the structure represented by $G_R - v_i$ exhibits some property $P$ of interest to biologists?


Some case studies will make explicit what properties 
* SarsCov2-5UTR contains various 'motifs' defined mostly empirically. 
* Predicting 'pins' (D. Szokoli)
