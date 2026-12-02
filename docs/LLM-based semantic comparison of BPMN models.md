Array 32 (2026) 101329 



<!-- Start of picture text -->
vee<br>Sere<br>ELSEVIER<br><!-- End of picture text -->

Contents lists available at ScienceDirect 

Array 

journal homepage: www.sciencedirect.com/journal/array 



<!-- Start of picture text -->
array:<br>ball<br><!-- End of picture text -->

# LLM-based semantic comparison of BPMN models 

Maryam Habba<sup>*</sup> , Samia Benabdellah Chaouni, Kebira Azbeg, Oumaima Elkhalfi 

_LIDSI, Faculty of Sciences Ain Chock, Hassan II University, Morocco_ 

|A R T I C L E I N F O|A B S T R A C T|
|---|---|
|_Keywords:_<br>BPMN<br>Large language models (LLMs)<br>Business process model comparison<br>Artificial intelligence<br>Virtual organizations|In the contemporary digital era, interconnectivity has become increasingly important for organizations across<br>numerous domains. The continuous evolution of Information and Communication Technologies (ICT) has<br>enabled organizations to improve efficiency and create added value through collaboration. However, business<br>process models developed independently by different organizations, partners, teams, or departments often<br>exhibit semantic and syntactic heterogeneities that reduce interoperability. This paper proposes an Artificial<br>Intelligence (AI)-based framework for comparing and harmonizing Business Process Model and Notation (BPMN)<br>models using Large Language Models (LLMs). The proposed approach combines the semantic capabilities of LLMs<br>with a rule-based formalization expressed in predicate logic to identify equivalent, homonymous, and isolated<br>BPMN elements. LLMs can help identify complex semantic relationships, including synonymy, paraphrase, and<br>homonymy, that go beyond simple lexical matching. Based on predefined renaming guidelines, the LLM de-<br>termines consistent target labels, enabling the semantic harmonization of pools, lanes, tasks, messages, and data<br>while preserving their intended meaning. The resulting harmonized BPMN models provide a consistent repre-<br>sentation of business processes, enabling semantic interoperability.|



## **1. Introduction** 

Nowadays, organizations increasingly rely on interconnectivity and collaboration in several domains. In fact, the emergence of Information and Communication Technologies (ICT) has facilitated interactions between organizations, partners, teams, and departments. However, business processes are often modeled independently by different partners in a virtual organization, by different teams within the same partner, or by different departments within a single organization. These independently created Business Process Model and Notation (BPMN) models frequently, include semantic and syntactic heterogeneities, which complicate their comparison, reduce semantic consistency, and affect interoperability. Furthermore, Artificial Intelligence (AI) has emerged as a key driver for innovation, offering advanced capabilities to support and enhance various domains. In particular, recent advances in Large Language Models (LLMs) have opened new perspectives for addressing semantic heterogeneities in business process models [1]. Unlike traditional approaches based on lexical resources or similarity measures, LLMs are capable of understanding contextual meaning and identifying semantic relationships between BPMN elements. Information Systems (IS) have become essential assets for organizations, enabling the integration and management of complex organizational 

processes. Given the presence of multiple abstraction levels within IS, ensuring proper alignment between these levels is a critical requirement for consistency and efficiency [2]. In addition to alignment across different abstraction levels, ensuring consistency among models belonging to the same abstraction level is equally important. In particular, business process models developed independently at the business process level should also be compared and harmonized to ensure semantic consistency and facilitate interoperability. 

## **2. Background** 

In the literature, numerous studies have demonstrated, quantitatively and qualitatively, that alignment between business and IT has a positive impact on organizational performance [3], [4,5]. The results confirm that organizations that align their business and IT strategies tend to achieve greater success than those that do not [6]. 

Information Systems are composed of multiple abstraction levels, including business requirements, business processes, and software systems. Ensuring consistency and alignment between these levels is essential for maintaining traceability and coherence throughout the system lifecycle [2]. 

Complementing inter-level alignment, consistency must also be 

* Corresponding author. 

> _E-mail address:_ maryam.habba.academic@gmail.com (M. Habba). 

https://doi.org/10.1016/j.array.2026.101329 Received 13 August 2026; Received in revised form 6 October 2026; Accepted 8 October 2026 

> Available online 8 October 2026 

2590-0056/© 2026 The Authors. Published by Elsevier Inc. This is an open access article under the CC BY license ( http://creativecommons.org/licenses/by/4.0/ ). 

_Array 32 (2026) 101329_ 

_M. Habba et al._ 

ensured among models belonging to the same abstraction level. At the business process level, BPMN models are often developed independently by different organizations, partners, teams, or departments, which may introduce semantic and syntactic heterogeneities. Therefore, comparing and harmonizing BPMN models at the same abstraction level represents a complementary step toward achieving overall alignment within Information Systems. 

## _2.1. Virtual organizations_ 

Virtual organizations are one of the contexts where different partners may develop their business process models independently. Virtual organizations have been defined as networked organizations supported by Information and Communication Technologies (ICT) for decades. The concept of virtual organization was first introduced in the 1980s and 1990s to specify new forms of organizing that cut across boundaries and enable geographically dispersed entities to cooperate dynamically toward shared goals [7,8]. A virtual organization brings together and generalizes multiple specialized concepts that are useful in designing computer systems and networks [9]. 

## _2.2. Artificial intelligence_ 

Artificial Intelligence (AI) plays an important role in many domains, where it transforms decision-making, improves efficiency, and opens up new opportunities [10]. For example, AI is used in the energy field to estimate battery states and support battery management [11]. In computer vision, AI is also used for object detection [12]. These examples show how AI methods can be applied to different types of problems and types of data. 

Machine Learning is a subfield of AI in which computer programs learn from data to improve performance on a task, rather than being explicitly programmed with all rules [13]. 

Natural Language Processing (NLP) is a subdomain of AI technology that allows computers to comprehend, analyse, and produce human languages using techniques from computational linguistics and machine learning [14]. Initial NLP models were based on rule-based systems and statistical approaches. They could achieve their goals in a particular task; however, they had a problem with understanding context and relationships between words and sentences, especially because of synonyms, abbreviations, and paraphrases [14]. 

The introduction of the Transformer architecture marked a significant advancement in NLP. It allows models to understand the meaning of words based on their context, learned from huge amounts of text. One of the best known such models is BERT (Bidirectional Encoder Representations from Transformers), which looks at the context around a word to better understand what it means [15]. Another model of this type is SBERT (Sentence-BERT), which is a newer version of BERT built specifically to turn whole sentences into vectors, making it easier to measure how similar two sentences are in meaning [16]. 

Large language models such as GPT, Claude, Gemini, and LLaMA represent a significant evolution in language models [17]. Trained on very large volumes of textual data, they can understand context, reasoning, and identifying complex semantic relationships [17]. Numerous scientific studies indicate the advantage of LLMs over traditional NLP models, as well as over models such as SBERT [18]. 

abbreviations, and complex semantic correspondences. Freestone and Karmaker Santu [18] note that SBERT remains an interesting solution when resources are limited, but that LLMs offer better accuracy for complex contextual tasks. 

Among the available LLMs, we have selected LLaMA for our experiments, not only based on its performance, but also from a practical standpoint. As noted in Llama 3 technical report by Meta AI [21], the Llama 3 family offers performance that matches state-of-the-art closed-source models like GPT-4 across a broad range of tasks related to language comprehension, reasoning, programming, and multilingualism, even though they are openly available. More importantly, the paper emphasizes that these models are available under an open, commercially permissive license that allows running them completely locally, without relying on paid third-party API [21]. 

## **3. Related work** 

A model-driven approach is proposed to generate a UML class diagram from a set of BPMN models [22,23]. This paper focuses on the comparison and harmonization of BPMN models belonging to the same abstraction level, namely the business process level. Independently developed models may contain various semantic and syntactic heterogeneities. 

The comparison and harmonization of BPMN models have been investigated in several studies. Existing approaches address different aspects of BPMN model comparison, merging, and transformation: 

Duran and Salaün [´ 24] propose an approach for comparing two BPMN process models by combining syntactic matching with semantic comparison. Their method first identifies syntactic differences between two BPMN models and then performs semantic comparison only on the identified differences using behavioural equivalence over Labelled Transition Systems (LTSs). 

Sungkono et al. [25] propose a graph-based approach for merging business process models based on the semantic similarity of activity labels. Their method combines semantic similarity techniques, including TF-IDF and SBERT, and uses the obtained similarity scores to merge semantically similar activities into a generic process model. 

Kbaier and Ghannouchi [26] propose a semantic approach for detecting similarities between business process models. Their method integrates semantic similarity measures with a genetic algorithm to identify correspondences between activities. 

Chaouni et al. [27] propose an ontology-based approach to resolve syntactic and semantic conflicts between BPMN models within a single application domain. Domain ontologies are used to identify semantic relationships and support model comparison before the generation of UML class diagram. 

Brdjanin et al. [28] propose an approach to derive a conceptual database model from a set of business process models. 

Bunk et al. [29] propose an approach for improving the semantic consistency of business process models using hypernym relations. Their method detects terminology inconsistencies between activity labels and recommends consistent labels based on hypernym hierarchies. 

Cruz et al. [30] propose an approach for generating a data model from a set of interrelated BPMN business process models. 

## _3.1. Comparison criteria_ 

## _2.3. Choosing an LLM_ 

Minaee et al. [17] found that LLMs including GPT, Claude, Gemini, and LLaMA understand context and reason about meaning better than traditional language-processing methods. Mahajan et al. [19] show that representations generated by LLMs capture meaning relationships better than traditional embedding models. The research on Prompt-Matcher by Feng et al. [20] shows that GPT-4 outperforms BERT and RoBERTa in schema matching tasks, particularly for identifying acronyms, 

In organizations, BPMN models are often created independently by different teams. That means that model comparison must consider different types of relationships between model elements. These relationships include: 

- **Identity (Id)** : Two terms have the same spelling and refer to the same concept. 

- **Inclusion (Inc):** One term is contained within another term. 

2 

_Array 32 (2026) 101329_ 

_M. Habba et al._ 

- **Abbreviation (Ab):** One term is an abbreviated form of another term. 

- **Acronym (Ac):** One term is formed from the initial letters of a multiword expression. 

- **Synonymy (S):** Two different terms refer to the same concept. 

- **Homonymy (Hm):** Two terms have the same spelling but refer to different concepts. 

- **Morphological variation (Mv):** Two terms differ only in their morphological form (e.g., singular/plural). 

- **Typographical variation (Tv):** Two terms differ only in formatting or writing conventions while referring to the same concept. 

- **Typographical error (Te):** One term contains a spelling or typing mistake. 

- **Paraphrase (P):** Two expressions use different wording but convey the same meaning. 

## **4. Proposed approach** 

Our proposed approach (Fig. 1) aims to compare a set of BPMN models by considering various heterogeneities. 

First, a set of BPMN models is provided as input. The LLM compares the BPMN elements by considering various semantic relationships, including identity, inclusion, abbreviation, acronym, synonymy, homonymy, morphological variation, typographical variation, typographical errors, and paraphrase. Based on these comparison results and a process of model comparison (Fig. 2), a correspondence table is constructed to classify equivalent, homonymous, and isolated elements. Finally, the renaming rules, supported by the LLM, are applied to harmonize the labels of the BPMN models. This process produces a set of homogeneous BPMN models. 

## _4.1. Illustrative BPMN models of a virtual organization_ 

Table 1 presents the different examples of comparison aspects considered in this study. 

## _3.2. Comparative analysis of approaches_ 

This section presents a comparative analysis of studies addressing BPMN model comparison. The analysis examines the different aspects considered in the comparison process, as well as the AI techniques and algorithms employed. Our objective is to highlight how existing approaches perform BPMN model comparison and the main purposes for which the models are compared. Table 2 summarizes the compared approaches according to the criteria presented in section 3.1. 

In Table 2, “x” indicates that the corresponding comparison aspect is considered by the approach, whereas “-” indicates that it is not considered. 

This comparative analysis shows that most existing approaches focus on identity, while only a few consider additional semantic and syntactic relationships between BPMN elements. This limits the ability to identify multiple types of semantic and syntactic heterogeneity during BPMN model comparison. 

Regarding AI techniques, the reviewed studies mainly rely on lexical databases, NLP techniques, semantic similarity measures, or optimization algorithms. More recent approaches incorporate transformer-based models such as SBERT, but none uses Large Language Models (LLMs) to identify multiple semantic and syntactic relationships during BPMN model comparison. 

Unlike the semantic, behavioral, ontology-based, graph-based, and transformer-based approaches discussed above, our approach combines an LLM with predicate-logic rules to identify and classify relationships between BPMN elements. These relationships are then used to support the semantic harmonization of BPMN models. The proposed approach is presented in detail in the following section. 

**Table 1** 

Examples of comparison aspects. 

|Type|Example in model<br>X|Example in model Y|
|---|---|---|
|Identity|Assistant|Assistant|
|Inclusion|Provider|Training Provider<br>i|
|Abbreviation|ID No.|Identification Number|
|Acronym|CV|i<br>Curriculum Vitae|
|Synonymy|Learner|Student|
|Homonymy|Invoice (of learner)|Invoice (of supplier)|
|Morphological<br>variation|Delivery|Deliveries|
|Typographical<br>variation|E-mail|email|
|Typographical error|Searrch Learner|-|
|Paraphrase|Display CV|View the learner's curriculum<br>vitae|



To illustrate the proposed approach, we consider three BPMN collaboration diagrams extracted from business process models of a virtual organization operating in the training and certification domain. The models are developed independently by different partners and different teams within the virtual organization. 

Model A (Fig. 3) involves the “Learner” presented as a black box pool and the “Training Provider”, which is represented by two lanes: “Assistant” and “Trainer”. The diagram describes the learner registration process. The process begins when the assistant receives the learner's CV. The CV is displayed, and the assistant searches in the system to determine whether the learner already exists. If the learner is not found, the assistant initiates the learner, enters the learner details, and saves the learner. Otherwise, the learner is displayed. The trainer then displays the learner, meets with the learner, initiates the registration, enters the registration details, and saves the registration. Finally, the assistant initiates the invoice, saves it, and sends it to the learner. 

Model B (Fig. 4) involves the “Supplier”, presented as a black-box pool, and the “Provider”, which is represented by two lanes: “Assistant” and “Instructor”. The diagram describes the procurement process of training materials for a learner. The process begins when the assistant searches for the learner and views the learner's curriculum vitae. Based on the learner's requirements, the assistant collects the required information, initiates a purchase order, enters the details of the purchase order, and saves the purchase order. The instructor views the purchase order, modifies it, and approves it. Finally, the assistant sends the purchase order to the supplier, and the supplier's invoice is received. 

Model C (Fig. 5) involves the “Student”, presented as a black-box pool, and the “Certification Organization”, which is represented by two lanes: “Assessment Coordinator” and “Evaluator”. The diagram describes the student certification process. The process begins when the assessment coordinator receives the assessment request. The student is then found and displayed, and the assessment is scheduled. The evaluator then displays the student, conducts the assessment, starts a report, edits the report details, and approves the report. Finally, the certification is issued, and the certificate is sent to the student. 

## _4.2. LLM comparison results_ 

This section presents the comparison results produced by the LLM. These results are used to identify relationships between elements. The comparison is based on identity, inclusion, abbreviation, acronym, synonymy, morphological variation, typographical variation, typographical error and paraphrase. 

To formally define our approach, we introduce a mathematical framework based on predicate logic. The comparison results are expressed using predicate logic. Since our approach compares BPMN models and relies on an LLM to reason about semantic correspondences, the BPMN models are first transformed into predicate logic representations. These representations are obtained through a set of model trans- 

3 

_Array 32 (2026) 101329_ 

_M. Habba et al.                                                                                                                                                                                                                                 Array_ 

**Table 2** 

Synthesis of approaches. 

|Ref.|Year|Id|Inc|Ab|Ac|S|Hm|Mv|Tv|Te|P|AI type/Algorithm|Main Objective|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|[24]|2026|x|-|-|-|-|-|-|-|-|-|-|Behavioral equivalence verification|
|[25]|2023|x|-|-|-|x|-|x|-|-|x|NLP/SBERT|i<br>Merging of BPMN models.|
|[26]|2023|x|-|-|-|x|-|x|-|-|-|NLP+ Genetic Algorithm|Similarity detection between BPMN models|
|[27]|2022|x|x|x|x|x|x|-|-|-|-|-|Business/IT Alignment|
|[28]|2020|x|-|-|-|-|-|-|-|-|-|-|BPMN to UML CD|
|[29]|2017|-|-|-|-|-|-|-|-|-|-|Lexical Database: BabelNet|Detect terminological inconsistencies in business process models|
|[30]|2015|x|-|-|-|-|-|-|-|-|-|-|BPMN to data model|





<!-- Start of picture text -->
i Processor<br>!modete comparizon<br>|<br>i .<br>f eeeeee eeeeee<br>ansan | |i + ELE L™_ sh mn a2<br>»/ ee<br>ralme | (ECT T=} [on|<br>| i (EET Ti<br>t<br>Wes os reend<br><!-- End of picture text -->

**Fig. 1.** Presentation of the proposed approach. 



<!-- Start of picture text -->
Ider<br>Star Posie [I i+] [I Fl<br>=Identify[+] =[+] | ‘seanIdentify[+] “iacy[+] homonymIdentify[+]  tants | >)ind<br><!-- End of picture text -->

**Fig. 2.** Process of model comparison. 

formations performed within the Model-Driven Architecture (MDA) framework. 

- _Element(e,M):_ The BPMN element Pool, Lane, Task, Message, or Data “e” belonging to the model “M”. 

- _Pool(P,M):_ The pool “P” belonging to the model “M”. 

- _Lane (L,P,M):_ The Lane “L” belonging to the pool “P” and the model “M”. 

- _Message (m, SourceP, TargetP,M):_ The message “m” relating the source Pool “SourceP” and the target Pool “TargetP”, belonging to the model “M”. 

- _Data(d,M):_ Represents a BPMN data element (i.e., Data Object, Data Store, Data Input, or Data Output) belonging to the BPMN model _M_ . 

- _Task (T, type, in, out, L, P, M):_ The task “T”, of type “type”, with the input data “in” and the output data “out”, belonging to the Lane “L”, the pool “P” and the model “M”. 

We also define the predicate below: 

- _Same Label_ ( _eli_ , _elj_ ): indicates that the elements _eli_ and _elj_ have identical labels after accounting for typographical variation and typographical error. 

In addition to the predicate representation of BPMN elements, we define a context function that extracts the structural information associated with each pool. This context is used by the LLM to perform semantic reasoning during the comparison process. 

- _C(P):_ denotes the context associated with the BPMN pool P. It's defined as: 

- _C(P)_ = _{ Lanes(P), Tasks(P)}_ 

**_LLM Result Pool(_** _Pi, C_ ( _Pi_ ) _, Pj, C_ ( ( _Pj_ ) _, r_ **_)_** _:_ Represents the result returned by the LLM after comparing the pools _Pi_ and _Pj_ , considering their respective structural contexts _C_ ( _Pi_ ) and _C_ ( ( _Pj_ ), where: 

_r_ ∈{ _Equivalent, NotEquivalent, Homonym_ } 

The LLM assigns the result “Equivalent” when it determines that the 

4 

_Array 32 (2026) 101329_ 

_M. Habba et al.                                                                                                                                                                                                                                 Array_ 



<!-- Start of picture text -->
a<br>{<br>A J: Learner exists? : aA]<br>& bearer ! search Nos Pitiate Beamer (Enter) |<br>© Display CV se <> wee, Learner}![ms<br>i B<br>‘Save Invoice<br>wv aes, Save Learner| cl<br>+ BS Registration : PQ<br>Fy Registartion<br>B teamer Registration H<br>é : 1) 5 : Registration<br>*eBetaisistration | Registration<br><!-- End of picture text -->

**Fig. 3.** Model A - Learner registration at the training provider. 



<!-- Start of picture text -->
Purchase Order H | Invoice<br>Or Becanniss.7 InformationsCollecte | >| PurchaseInitiate Order a ofEnterPurc t h asee DetailsOrder 'invoice:> 7<br>sz:? ©) View the :ere: ms : '' Invoice<br>if= _ ‘EELearner's % Ce: eee H<br>2 seamers seed "orer | ; O<br>Purchase Purchase H<br>Curriculum Order Order 1|<br>‘Vitae Order Purchase |<br>= sendthe ||. 1)<br>Purchase Order Purchase‘Order<br>ism; om | eee Modify the “Approve the | F| 1)<br>é 0 Purchase Order: Purchase Order 2 Purchase<br>Tf Order<br><!-- End of picture text -->

**Fig. 4.** Model B - training material procurement at the training provider. 

5 

_Array 32 (2026) 101329_ 

_M. Habba et al.                                                                                                                                                                                                                                 Array_ 



<!-- Start of picture text -->
| Aumert | ceria<br>t<br>7 - |<br>3 © Studenta Student ssment H'<br>§ | E Student Student =Send<br>: Certificate<br>&<br>6<br>&2<br>3<br>§<br>BE seudent |.) “Display Start Report | RPO" | aie Deatilsof approve Bae Fertiveae<br>Assessment<br>Report Report<br><!-- End of picture text -->

**Fig. 5.** Model C - student assessment and certification at the certification organization. 

two pools represent the same BPMN participant by considering both their labels and their structural contexts. This decision may rely on identity, inclusion, abbreviation, acronym, synonymy, morphological variation, typographical variation, typographical error, or paraphrase between the pool labels, while taking into account their structural contexts. 

The LLM assigns “Homonym” when it determines that the two pools have equivalent labels but represent different BPMN participants according to their structural contexts. 

Otherwise, the LLM assigns the result “NotEquivalent”. 

**_LLM Result Lane(_** _Li, Lj, r_ **_)_** _:_ Represents the result returned by the LLM after comparing the lanes _Li_ and _Lj_ , where: 

## _r_ ∈{ _Equivalent, NotEquivalent_ } 

The LLM assigns the result “Equivalent” when it determines that two lanes represent the same BPMN role. The decision may rely on identity, inclusion, abbreviation, acronym, synonymy, morphological variation, typographical variation, typographical error, or paraphrase between the lane labels. 

Otherwise, the LLM assigns the result “NotEquivalent”. **_LLM Result Message_** ( **mi** _,_ **mj** _,_ **r** ) _:_ Represents the result returned by the LLM after comparing the messages _mi_ and _mj_ , where: 

## _r_ ∈{ _Equivalent, NotEquivalent_ } 

The LLM assigns the result “Equivalent” when it determines that the labels of the two messages refer to the same business communication. This decision may rely on identity, inclusion, abbreviation, acronym, synonymy, morphological variation, typographical variation, typographical error, or paraphrase between the message labels. 

Otherwise, the LLM assigns the result “NotEquivalent”. **_LLM Result Data_** ( **di** _,_ **dj** _,_ **r** ) **_:_** Represents the result returned by the LLM after comparing the labels of data _di_ and _dj_ , where: 

_r_ ∈{ _Equivalent, NotEquivalent_ } 

The LLM assigns the result “Equivalent” when it determines that the labels of the two data refer to the same business element. This decision may rely on identity, inclusion, abbreviation, acronym, synonymy, morphological variation, typographical variation, typographical error, or paraphrase between the data labels. 

Otherwise, the LLM assigns the result “NotEquivalent”. **_LLM Result Task_** ( **Ti** _,_ **Tj** _,_ **_r_** ): Represents the result returned by the 

LLM after comparing the labels of tasks **Ti** and **Tj,** where: 

## _r_ ∈{ _Equivalent, NotEquivalent_ } 

The result “Equivalent” is assigned when the labels of the two tasks refer to the same business activity. This decision may rely on identity, abbreviation, acronym, synonymy, morphological variation, typographical variation, typographical error, or paraphrase between the task labels. Some relations may be identified using deterministic checks without requiring an LLM call. 

Otherwise, the LLM assigns the result “NotEquivalent”. 

In general, a task that uses or produces data can be linked to a data element in the BPMN model. In this case, the input or output data can be directly considered in the comparison. However, this link may not always be explicitly modeled. For example, a modeler may omit some data elements or include them only for some tasks, especially in a condensed model. To consider such cases, our approach can also use the business object expressed in the task label. Here, we assume that the business object and its corresponding data element have the same label in the same model. 

We define the predicates related to corresponding object of a task as follows: 

Corresponding Object(T, o): indicates that “o” is the business object associated with task “T". 

Direct Object(T, do): “do” is the direct object extracted from the task 

6 

_Array 32 (2026) 101329_ 

_M. Habba et al._ 

label “T”. 

Input Data(T, d): “d” is the input data of the task T. Output Data(T, d): “d” is the output data of the task T. Task Type(T, type): Task T has a type “type”, where type ∈ {User, Service, Script, Business Rule, Send, Receive}. 

In the rules below, “-” represents any value (whether present or absent), whereas “∅” means that the corresponding field is empty. 



- ∧ **InputData** ( **T** _,_ **o** )] ⇒ **CorrespondingObject** ( **T** _,_ **o** ) 

**_LLM Result Task Action_** ( **_T_** _,_ **_Create_** _,_ **_r_** ) **:** represents the result returned by the LLM after comparing the action expressed by task T with the reference action “Create”, where: 

_r_ ∈{ _Equivalent, NotEquivalent_ } 

- **A task without input or output data** 

- [ **Task** ( **T** _,_ **type** _,_ ∅ _,_ ∅ _,_ **L** _,_ **P** _,_ **M** ) ∧ **DirectObject** ( **T** _,_ **o** ) ∧∃ **d** ( **Data** ( **d** _,_ **M** ) 

- ∧ **SameLabel** ( **o** _,_ **d** ))] ⇒ **CorrespondingObject** ( **T** _,_ **o** ) 

The LLM assigns the result “Equivalent” when it determines that the action expressed by task T is equivalent to “Create”, for example through identity, synonymy, morphological variation, typographical variation, typographical error, or paraphrase. 

Otherwise, the LLM assigns the result “NotEquivalent”. 

- **Send, user task, service task, script task or business rule task with output data** 

- [( **Task** ( **T** _,_ **Send** _,_ − _,_ **out** _,_ **L** _,_ **P** _,_ **M** ) ∨ **Task** ( **T** _,_ **User** _,_ − _,_ **out** _,_ **L** _,_ **P** _,_ **M** ) 

- ∨ **Task** ( **T** _,_ **Service** _,_ − _,_ **out** _,_ **L** _,_ **P** _,_ **M** ) 

- ∨ **Task** ( **T** _,_ **Script** _,_ − _,_ **out** _,_ **L** _,_ **P** _,_ **M** ) 

- ∨ **Task** ( **T** _,_ **BusinessRule** _,_ − _,_ **out** _,_ **L** _,_ **P** _,_ **M** )) 

- ∧ **OutputData** ( **T** _,_ **o** )] ⇒ **CorrespondingObject** ( **T** _,_ **o** ) 

- **Send task with input data** 

- [ **Task** ( **T** _,_ **Send** _,_ **in** _,_ ∅ _,_ **L** _,_ **P** _,_ **M** ) ∧ **DirectObject** ( **T** _,_ **o** ) 

- ∧∃ **d** ( **Data** ( **d** _,_ **M** ) 

- ∧ **SameLabel** ( **o** _,_ **d** ))] ⇒ **CorrespondingObject** ( **T** _,_ **o** ) 

- **User task, service task, script task or business rule task with input data** 

- [( **Task** ( **T** _,_ **User** _,_ **in** _,_ ∅ _,_ **L** _,_ **P** _,_ **M** ) ∨ **Task** ( **T** _,_ **Service** _,_ **in** _,_ ∅ _,_ **L** _,_ **P** _,_ **M** ) ∨ **Task** ( **T** _,_ **Script** _,_ **in** _,_ ∅ _,_ **L** _,_ **P** _,_ **M** ) 

- ∨ **Task** ( **T** _,_ **BusinessRule** _,_ **in** _,_ ∅ _,_ **L** _,_ **P** _,_ **M** )) 

- ∧ **InputData** ( **T** _,_ **o** )] ⇒ **CorrespondingObject** ( **T** _,_ **o** ) 

## _4.3. Comparison rules_ 

The following predicates define the final equivalence and homonymy rules based on the results returned by the LLM, to create the correspondence table. 

## **Rule 1: Rule of equivalent pools** 

**Equivalence Pools** ( **Pi** _,_ **Pj** _,_ **Mi** _,_ **Mj** ) ⇔ [ **Pool** ( **Pi** _,_ **Mi** ) ∧ **Pool** ( **Pj** _,_ **Mj** ) ∧ **LLMResultPool** ( **Pi** _,_ **C** ( **Pi** ) _,_ **Pj** _,_ **C** ( **Pj** ) _,_ **Equivalent** )] 

Two pools Pi and Pj are equivalent if and only if the LLM returns the result “Equivalent” after comparing their labels and their respective structural contexts. 

**Example** : The pools “Training Provider” (Model A) and “Provider” (Model B) are identified as equivalent based on label inclusion. **Rule 2: Rule of homonym pools** 

**Homonym Pools** ( **Pi** _,_ **Pj** _,_ **Mi** _,_ **Mj** ) ⇔ [ **Pool** ( **Pi** _,_ **Mi** ) ∧ **Pool** ( **Pj** _,_ **Mj** ) ∧ **LLMResultPool** ( **Pi** _,_ **C** ( **Pi** ) _,_ **Pj** _,_ **C** ( **Pj** ) _,_ **Homonym** )] 

Two pools Pi and Pj are homonyms if and only if the **LLMResultPool** ( **Pi** _,_ **C** ( **Pi** ) _,_ **Pj** _,_ **C** ( **Pj** ) _,_ **Homonym** ) is true after the LLM compares their labels and their respective structural contexts. 

**Rule 3: Rule of equivalent lanes** 

**Equivalence Lanes** ( **Li** _,_ **Lj** _,_ **Mi** _,_ **Mj** ) ⇔ [ **Lane** ( **Li** _,_ **Pi** _,_ **Mi** ) ∧ **Lane** ( **Lj** _,_ **Pj** _,_ **Mj** ) ∧ **LLMResultPool** ( **Pi** _,_ **C** ( **Pi** ) _,_ **Pj** _,_ **C** ( **Pj** ) _,_ **Equivalent** ) ∧ **LLMResultLane** ( **Li** _,_ **Lj** _,_ **Equivalent** )] 

- **Receive task with output data** 

- [ **Task** ( **T** _,_ **Receive** _,_ ∅ _,_ **out** _,_ **L** _,_ **P** _,_ **M** ) ∧ **DirectObject** ( **T** _,_ **o** ) ∧∃ **d** ( **Data** ( **d** _,_ **M** ) 

- ∧ **SameLabel** ( **o** _,_ **d** ))] ⇒ **CorrespondingObject** ( **T** _,_ **o** ) 

Two lanes Li and Lj are equivalent if and only if their parent pools are equivalent and the LLM identifies the comparison result as “Equivalent” after comparing their labels. 

**Example** : The lanes “Trainer” (Model A) and “Instructor” (Model B) are identified as equivalent based on synonymy between their labels. **Rule 4: Rule of homonym lanes** 

- **Receive task with input data** 

**Homonym Lanes** ( **Li** _,_ **Lj** _,_ **Mi** _,_ **Mj** ) ⇔ [ **Lane** ( **Li** _,_ **Pi** _,_ **Mi** ) ∧ **Lane** ( **Lj** _,_ **Pj** _,_ **Mj** <u>)</u> ∧ **SameLabel** ( **Li** _,_ **Lj** ) ∧ ( **LLMResultPool** ( **Pi** _,_ **C** ( **Pi** ) _,_ **Pj** _,_ **C** ( **Pj** ) _,_ **NotEquivalent** ) ∨ **Homonym Pools** ( **Pi** _,_ **Pj** _,_ **Mi** _,_ **Mj** ))] 

7 

_Array 32 (2026) 101329_ 

_M. Habba et al._ 

Two lanes Li and Lj are considered homonyms if and only if they have the same label while their parent pools are not equivalent or are identified as homonyms. 

## **Rule 5: Rule of equivalent messages** 

Two data **di** and **dj** are equivalent if and only if they belong to the BPMN models Mi and Mj, the LLM identifies their labels as equivalent, and two additional conditions are satisfied. First, there must be no pair 

**Equivalence Messages** ( **mi** _,_ **mj** _,_ **Mi** _,_ **Mj** ) ⇔ [ **Message** ( **mi** _,_ **SourcePi** _,_ **TargetPi** _,_ **Mi** ) ∧ **Message** ( **mj** _,_ **SourcePj** _,_ **TargetPj** _,_ **Mj** ) ∧ (( **LLMResultPool** ( **SourcePi** _,_ **C** ( **SourcePi** ) _,_ **SourcePj** _,_ **C** ( **SourcePj** ) _,_ **Equivalent** ) ∧ **LLMResultPool** ( **TargetPi** _,_ **C** ( **TargetPi** ) _,_ **TargetPj** _,_ **C** ( **TargetPj** ) _,_ **Equivalent** )) ∨ ( **LLMResultPool** ( **SourcePi** _,_ **C** ( **SourcePi** ) _,_ **TargetPj** _,_ **C** ( **TargetPj** ) _,_ **Equivalent** ) ∧ **LLMResultPool** ( **TargetPi** _,_ **C** ( **TargetPi** ) _,_ **SourcePj** _,_ **C** ( **SourcePj** ) _,_ **Equivalent** )<sup>))</sup> ∧ **LLMResultMessage** ( **mi** _,_ **mj** _,_ **Equivalent** )<sup>]</sup> 

of homonymous messages having the same labels as the compared data. Second, the data must not be created by tasks belonging to homonymous Two messages **mi i** and **mj j** are equivalent if and only if the LLM or non-equivalent pools. identifies their labels as equivalent and they connect the same pair of **Examples** : equivalent pools. The data “Learner” (Model A) and “Learners” (Model B) are identi- **Rule 6: Rule of homonym messages** fied as equivalent because their labels are equivalent based on 

Two messages **mi i** and **mj j** are equivalent if and only if the LLM identifies their labels as equivalent and they connect the same pair of equivalent pools. 

**Homonym Messages** ( **mi** _,_ **mj** _,_ **Mi** _,_ **Mj** ) ⇔ [ **Message** ( **mi** _,_ **SourcePi** _,_ **TargetPi** _,_ **Mi** ) ∧ **Message** ( **mj** _,_ **SourcePj** _,_ **TargetPj** _,_ **Mj** ) ∧ **SameLabel** ( **mi** _,_ **mj** ) ∧ (( **LLMResultPool** ( **SourcePi** _,_ **C** ( **SourcePi** ) _,_ **SourcePj** _,_ **C** ( **SourcePj** ) _,_ **NotEquivalent** ) ∨ **LLMResultPool** ( **TargetPi** _,_ **C** ( **TargetPi** ) _,_ **TargetPj** _,_ **C** ( **TargetPj** ) _,_ **NotEquivalent** )) ∧ ( **LLMResultPool** ( **SourcePi** _,_ **C** ( **SourcePi** ) _,_ **TargetPj** _,_ **C** ( **TargetPj** ) _,_ **NotEquivalent** ) ∨ **LLMResultPool** ( **TargetPi** _,_ **C** ( **TargetPi** ) _,_ **SourcePj** _,_ **C** ( **SourcePj** ) _,_ **NotEquivalent** )<sup>))]</sup> 

Two messages **mi** and **mj** are homonyms if and only if they have the same label, but for each possible pairing of their connected pools, at least one pair of pools is identified as not equivalent. 

**Example** : The messages “Invoice” (Model A) and “Invoice” (Model B) are identified as homonyms because they have the same label, while there is no equivalent pairing of the pools connected to these messages. 

morphological variation. The data “Learner” (Model A) and “Student” (Model C) are identified as equivalent because their labels are equivalent based on synonymy. The data “CV” (Model A) and “Curriculum Vitae” (Model B) are identified as equivalent because their labels correspond through an abbreviation. 

**Rule 7: Rule of equivalent data** 

**Equivalence Data** ( **di** _,_ **dj** _,_ **Mi** _,_ **Mj** ) ⇔ [ **Data** ( **di** _,_ **Mi** ) ∧ **Data** ( **dj** _,_ **Mj** ) ∧ **LLMResultData** ( **di** _,_ **dj** _,_ **Equivalent** ) ∧¬( ∃ **mi** _,_ **mj** ( **Homonym Messages** ( **mi** _,_ **mj** _,_ **Mi** _,_ **Mj** ) ∧ **SameLabel** ( **di** _,_ **mi** ) ∧ **SameLabel** ( **dj** _,_ **mj** ) ) ∨∃ **Ti** _,_ **Tj** _,_ **Pi** _,_ **Pj** ( **Task** ( **Ti** _,_ − _,_ − _,_ **di** _,_ − _,_ **Pi** _,_ **Mi** ) ∧ **Task** ( **Tj** _,_ − _,_ − _,_ **dj** _,_ − _,_ **Pj** _,_ **Mj** ) ∧ **LLMResultTaskAction** ( **Ti** _,_ **Create** _,_ **Equivalent** ) ∧ **LLMResultTaskAction** ( **Tj** _,_ **Create** _,_ **Equivalent** ) ∧ ( **Homonym Pools** ( **Pi** _,_ **Pj** _,_ **Mi** _,_ **Mj** ) ∨ **LLMResultPool** ( **Pi** _,_ **C** ( **Pi** ) _,_ **Pj** _,_ **C** ( **Pj** ) _,_ **NotEquivalent** ))))] 

8 

_Array 32 (2026) 101329_ 

**Rule 8: Rule of homonym data** 

_M. Habba et al.                                                                                                                                                                                                                                 Array_ 

**Homonym Data** ( **di** _,_ **dj** _,_ **Mi** _,_ **Mj** ) ⇔ [ **Data** ( **di** _,_ **Mi** ) ∧ **Data** ( **dj** _,_ **Mj** ) ∧ **SameLabel** ( **di** _,_ **dj** ) ∧ ( ∃ **mi** _,_ **mj** ( **Homonym Messages** ( **mi** _,_ **mj** _,_ **Mi** _,_ **Mj** ) ∧ **SameLabel** ( **di** _,_ **mi** ) ∧ **SameLabel** ( **dj** _,_ **mj** )) ∨∃ **Ti** _,_ **Tj** _,_ **Pi** _,_ **Pj** ( **Task** ( **Ti** _,_ − _,_ − _,_ **di** _,_ − _,_ **Pi** _,_ **Mi** ) ∧ **Task** ( **Tj** _,_ − _,_ − _,_ **dj** _,_ − _,_ **Pj** _,_ **Mj** ) ∧ **LLMResultTaskAction** ( **Ti** _,_ **Create** _,_ **Equivalent** ) ∧ **LLMResultTaskAction** ( **Tj** _,_ **Create** _,_ **Equivalent** ) ∧ ( **Homonym Pools** ( **Pi** _,_ **Pj** _,_ **Mi** _,_ **Mj** ) ∨ **LLMResultPool** ( **Pi** _,_ **C** ( **Pi** ) _,_ **Pj** _,_ **C** ( **Pj** ) _,_ **NotEquivalent** <u>))))]</u> 

Two data **di** and **dj** are homonymous if and only if they belong to the BPMN models Mi and Mj, they have the same label, and at least one of the following two conditions is satisfied. In the first case, there exists a pair of homonymous messages whose labels correspond to those of the compared data objects. In this case, the homonymy of the messages indicates that the data represent different business concepts. In the second case, the data may be produced by tasks whose actions are identified by the LLM as equivalent to “Create” and that belong to homonymous or non-equivalent pools. This indicates that the data are created independently by different business participants and therefore represent different business concepts. 

**Example** : 

The data “Invoice” (Model A) and “Invoice” (Model B) are identified as homonyms because their labels are equivalent, but they are associated with a pair of homonymous messages, indicating that they represent different business concepts. 

Two tasks _Ti_ and _Tj_ are equivalent if and only if they belong to the BPMN models _Mi_ and _Mj_ , respectively, have the same task type, the LLM identifies their labels as equivalent, and their corresponding objects refer to equivalent data elements. 

**Example** : 

The task “Display CV” (Model A) and “View the Learner's Curriculum Vitae” (Model B) are identified as equivalent because their labels are related through a paraphrase. 

**Rule 11: Rule of homonym tasks** 

## **Rule 9: Rule of homonym corresponding objects** 

**Homonym CorrespondingObjects** ( **oi** _,_ **oj** _,_ **Mi** _,_ **Mj** ) ⇔ [∃ **Ti** _,_ **Tj** _,_ **Pi** _,_ **Pj** ( **Task** ( **Ti** _,_ − _,_ − _,_ − _,_ − _,_ **Pi** _,_ **Mi** ) ∧ **Task** ( **Tj** _,_ − _,_ − _,_ − _,_ − _,_ **Pj** _,_ **Mj** ) ∧ **CorrespondingObject** ( **Ti** _,_ **oi** ) ∧ **CorrespondingObject** ( **Tj** _,_ **oj** ) ∧∃ **di** _,_ **dj** ( **Homonym Data** ( **di** _,_ **dj** _,_ **Mi** _,_ **Mj** ) ∧ **SameLabel** ( **oi** _,_ **di** ) ∧ **SameLabel** ( **oj** _,_ **dj** )))] 

Two corresponding objects **oi** and **oj** are homonymous if and only if they belong to the BPMN models Mi and Mj, and there exists a pair of homonymous data whose labels correspond to those of the compared corresponding objects. In this case, the homonymy of the data indicates that the corresponding objects represent different business objects despite their equivalent labels. 

In the proposed approach, task comparison focuses on tasks with an identified corresponding object. Manual tasks without a corresponding object are not considered, as they do not involve data elements that need to be harmonized across the compared models. 

**Rule 10: Rule of equivalent tasks** 

**Homonym Tasks** ( **Ti** _,_ **oi** _,_ **Tj** _,_ **oj** _,_ **Mi** _,_ **Mj** )⇔[ **Task** ( **Ti** _,_ **typei** _,_ **ini** _,_ **outi** _,_ **Li** _,_ **Pi** _,_ **Mi** ) ∧ **Task** ( **Tj** _,_ **typej** _,_ **inj** _,_ **outj** _,_ **Lj** _,_ **Pj** _,_ **Mj** )∧( **typei** = **typej** ) 

∧ **SameLabel** ( **Ti** _,_ **Tj** )∧ **CorrespondingObject** ( **Ti** _,_ **oi** ) ∧ **CorrespondingObject** ( **Tj** _,_ **oj** )∧∃ **di** _,_ **dj** ( **Data** ( **di** _,_ **Mi** )∧ **Data** ( **dj** _,_ **Mj** ) ∧ **SameLabel** ( **oi** _,_ **di** )∧ **SameLabel** ( **oj** _,_ **dj** ) ∧¬ **Equivalence Data** ( **di** _,_ **dj** _,_ **Mi** _,_ **Mj** ))<sup>]</sup> 

Two tasks _Ti_ and _Tj_ are homonyms if and only if they belong to the BPMN models _Mi_ and _Mj_ , respectively, have the same task type, have the 

**Equivalence Tasks** ( **Ti** _,_ **oi** _,_ **Tj** _,_ **oj** _,_ **Mi** _,_ **Mj** ) ⇔ [ **Task** ( **Ti** _,_ **typei** _,_ **ini** _,_ **outi** _,_ **Li** _,_ **Pi** _,_ **Mi** ) ∧ **Task** ( **Tj** _,_ **typej** _,_ **inj** _,_ **outj** _,_ **Lj** _,_ **Pj** _,_ **Mj** ) ∧ ( **typei** = **typej** ) ∧ **LLMResultTask** ( **Ti** _,_ **Tj** _,_ **Equivalent** ) ∧ **CorrespondingObject** ( **Ti** _,_ **oi** ) ∧ **CorrespondingObject** ( **Tj** _,_ **oj** ) ∧∃ **di** _,_ **dj** ( **Equivalence Data** ( **di** _,_ **dj** _,_ **Mi** _,_ **Mj** ) ∧ **SameLabel** ( **oi** _,_ **di** ) ∧ **SameLabel** ( **oj** _,_ **dj** ))<sup>]</sup> 

9 

_Array 32 (2026) 101329_ 

_M. Habba et al._ 

**Table 3** 

Predefined renaming guidelines. 

|Comparison result|Renaming guideline|
|---|---|
|Identity|Preserve the original label|
|Inclusion|Select the most complete and descriptive label|
|Abbreviation|Replace the abbreviation with its expanded form|
|Acronym|Replace the acronym with its expanded form|
|Synonymy|Select the preferred domain term|
|Morphological<br>variation|Convert the label to its singular form|
|Typographical<br>variation|Normalize formatting inconsistencies (e.g.,“E-mail” →<br>“Email”)|
|Typographical error|Correct spelling mistakes|
|Paraphrase|Select the most concise and semantically clear expression|
|Homonymy|Generate two distinct labels that clearly disambiguate the<br>meanings of the homonymous elements|
|Isolated element|Preserve the original label if it is correct; otherwise, correct<br>typographical or formatting errors.|



same label, and their corresponding objects refer to data elements that are not equivalent. 

according to one of the equivalence rules of pools, lanes, messages, data or tasks. 

For homonymous messages, the source and target pools are provided to the LLM as context. This context helps the LLM distinguish messages with the same label and propose different target labels. The homonymy relation is already identified during the comparison phase. 

Then, we define a generic predicate of homonymous elements: 

**HomonymElements** ( ~~(~~ **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** )⇔ **Homonym Pools** ( ( **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** ) ∨ **Homonym Lanes** ( ~~<u>(</u>~~ **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** ) ∨ **Homonym Messages** ( ~~(~~ **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** ) ∨ **Homonym** - **Data** ( **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** ) ∨∃ **oi** _,_ **ojHomonym Tasks** ( **ei** _,_ **oi** _,_ **ej** _,_ **oj** _,_ **Mi** _,_ **Mj** ) 

**_Homonym Elements(_** _ei,ej,Mi,Mj_ **_)_** _:_ Indicates that the BPMN elements _ei_ and _ej_ , belonging respectively to models _Mi_ and _Mj_ , are homonymous according to one of the homonym rules of pools, lanes, messages, data or tasks. 

Rule of renaming equivalent elements: 

## **EquivalentElements** ( ( **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** ) 

## _4.4. Renaming BPMN model elements_ 

After the comparison phase, the BPMN elements are renamed according to the predefined renaming guidelines presented in Table 3. Equivalent elements receive the same target label, whereas homonymous elements receive different target labels to distinguish their meanings. For isolated elements, the original label is preserved if it is correct. Otherwise, typographical errors are corrected. 

Equivalent elements are organized into groups. Each group contains elements identified as equivalent, either directly or through other equivalent elements. All elements in the same group receive the same target label. This ensures consistent renaming of equivalent elements. 

**_Label(e):_** denotes the label of the BPMN element e before renaming. **_LLM Target Label Equi(_** _ea, eb, lt_ **_)_** _:_ Represents the result returned by the LLM, where _lt_ is the target label assigned to the equivalent BPMN elements _ea_ and _eb_ . 

**_LLM Target Label Hom(ea_** _,_ **_eb_** _,_ **_lta_** _,_ **_ltb )_** : Represents the result returned by the LLM, where _lta_ and _ltb_ are the target labels assigned to the homonymous BPMN elements _ea_ and _eb_ , respectively. 

**_Rename(_** _e, lo, lt_ **_)_** _:_ Indicates that the original label _lo_ of the BPMN element _e_ is replaced by the target label _lt_ . 

We define a generic predicate of equivalent elements: 

- **EquivalentElements** ( ( **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** )⇔ **Equivalence Pools** ( ( **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** ) ∨ **Equivalence** ~~-~~ **Lanes** ( **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** ) ∨ **Equivalence Messages** ( ( **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** ) ∨ **Equivalence Data** ( ( **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** ) 

∨∃ **oi** _,_ **ojEquivalence Tasks** ( **ei** _,_ **oi** _,_ **ej** _,_ **oj** _,_ **Mi** _,_ **Mj** ) 

**_Equivalent Elements(_** _ei,ej,Mi,Mj_ **_)_** _:_ Indicates that the BPMN elements _ei_ and _ej_ , belonging respectively to models _Mi_ and _Mj_ , are equivalent 

- ∧ **LLMTargetLabelEqui** ( ( **ei** _,_ **ej** _,_ **lt** ) ⇒ **Rename** ( **ei** _,_ **Label** ( **ei** ) _,_ **lt** ) ∧ **Rename** ( ( **ej** _,_ **Label** ( ( **ej** ) _,_ **lt** ) 

Rule of renaming homonym elements: 



We also define the following predicate: 

**Isolated Element(** _ei, Mi_ **)** : Indicates that the BPMN element _ei_ , belonging to model _Mi_ , has no equivalent or homonymous element in the other models. 

- **IsolatedElement** ( **ei** _,_ **Mi** ) ⇔ **Element** ( **ei** _,_ **Mi** ) ∧¬∃ **ej** _,_ **Mj** ( ( **Mj** ∕= **Mi** ∧ ( ( **EquivalentElements** ( ( **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** ) ∨ **HomonymElements** ( ( **ei** _,_ **ej** _,_ **Mi** _,_ **Mj** ))) 

**_LLM Target LabelIso(ei_** _,_ **_lt):_** Represents the result returned by the LLM, where _lt_ is the target label selected for the isolated BPMN element _ei_ . The target label either preserves the original label or corrects typographical errors when necessary. 

## **IsolatedElement** ( **ei** _,_ **Mi** ) 

## ∧ **LLMTargetLabelIso** ( **ei** _,_ **lt** ) ⇒ **Rename** ( **ei** _,_ **Label** ( **ei** ) _,_ **lt** ) 

**Example:** The task “Edit Deatils of the Report” (Model C) must be named “Edit Details of the Report”. 

**Target Label(** _e, lt_ **)** : Indicates that _lt_ is the final target label determined for the BPMN element _e_ , whether the element is equivalent, homonymous, or isolated. 



<!-- Start of picture text -->
POOL DECISION TABLE<br>Model A Model B Model C Relation Decision Group_ID<br>Learner - Student Synonymy Equivalence Elements G1<br>Training Provider Provider - Inclusion Equivalence Elements 2<br>- Supplier - None Isolated Element -<br>- - Certification Organization None Isolated_Element -<br><!-- End of picture text -->

**Fig. 6.** Comparison results for pools. 

10 

_Array 32 (2026) 101329_ 

_M. Habba et al.                                                                                                                                                                                                                                 Array_ 



<!-- Start of picture text -->
LANE DECISION TABLE<br>Model 1 Pool 1 Lane 1 Model 2 Pool 2 _—_Lane 2 Relation Decision<br>A Training Provider Assistant B Provider Assistant Identity Equivalence _Lanes<br>A Training Provider Trainer B Provider Instructor Synonymy Equivalence_Lanes<br>C Certification Organization Assessment Coordinator None Isolated Element<br>C Certification Organization Evaluator None Isolated Element<br><!-- End of picture text -->

**Fig. 7.** Comparison results for lanes. 



<!-- Start of picture text -->
MESSAGE DECISION TABLE<br>Model_A<br>A Message_AInvoice Model_BB MessageInvoiceB IdentityRelation Homonym MessagesDecision No equivalent pairing of connected Reasonpools.<br>A wv None Isolated Element<br>B Purchase Order None Isolated Element<br>C Assessment Request None Isolated Element<br>c Certificate None Isolated Element<br><!-- End of picture text -->

**Fig. 8.** Comparison results for messages. 



<!-- Start of picture text -->
FINAL DATA CLASSIFICATION<br>Model_A Data_A Model_B Data B Relation Decision Reason<br>A w B Curriculum Vitae Abbreviation Equivalence<br>A Learner 8 Learners MorphologicalVariation Equivalence DataData NoNo homonymyhomonymy contextcontext<br>A Invoice B Invoice Identity Homonym Data Homonymous messages<br>A Learner c Student Synonymy Equivalence Data No homonymy context<br>B Learners c Student Synonymy EquivalenceData No homonymy context<br>A Registration None Isolated Element<br>B Purchase Order None Isolated_Element<br>c Report None Isolated Element<br>c Certificate None Isolated_Element<br><!-- End of picture text -->

**Fig. 9.** Comparison results for data. 



<!-- Start of picture text -->
FINAL TASK CLASSIFICATION<br>Model_A Task_A Model_B Task B Relation Decision<br>A Display Cv B View the Learner's Curriculum Vitae Paraphrase Equivalence_Tasks<br>A Searrch Learner B Search Learner TypographicalError Equivalence_Tasks<br>A Searrch Learner c Find Student Paraphrase Equivalence_Tasks<br>A Display Learner c Display Student Paraphrase Equivalence_Tasks<br>B Search Learner c Find Student Paraphrase Equivalence_Tasks<br><!-- End of picture text -->

**Fig. 10.** Comparison results for tasks. 

**TargetLabel** ( **_e_** _,_ **lt** ) ⇔ ∃ **lo Rename** ( **e** _,_ **lo** _,_ **lt** ) 

Target label consistency: 

To improve naming consistency, previously assigned target labels are also considered during renaming. If the same label in the same BPMN model has already been renamed, its target label is reused. Otherwise, the LLM determines a new target label using the renaming guidelines. For example, if the pool “Learner” in Model A is renamed “Student”, the same target label is used for the data element “Learner” in Model A. 

**Previous Target Label(** ei _,_ lt **)** : Indicates that an element with the same original label as ei in the same BPMN model, has already been assigned the target label lt. 

**Previously Renamed(** ek): Indicates that the BPMN element ek has already been processed during the renaming process. 

**PreviousTargetLabel** ( **ei** _,_ **lt** ) ⇔ ∃ **ek** _,_ **Mi** ( **Element** ( **ei** _,_ **Mi** ) 

- ∧ **Element** ( **ek** _,_ **Mi** ) ∧ **SameLabel** ( **ei** _,_ **ek** ) ∧ **PreviouslyRenamed** ( **ek** ) 

- ∧ **TargetLabel** ( **ek** _,_ **lt** )) 

Propagation of data and message labels. 

If an isolated message **_mi_** and a data **_di_** in the same BPMN model share the same original label, the message element is renamed using the final target label determined for the data element: 

- **IsolatedElement** ( **mi** _,_ **Mi** ) ∧ **Message** ( **mi** _,_ **SourcePi** _,_ **TargetPi** _,_ **Mi** ) 

- ∧ **Data** ( **di** _,_ **Mi** ) ∧ **SameLabel** ( **mi** _,_ **di** ) 

- ∧ **TargetLabel** ( **di** _, lt_ ) ⇒ **Rename** ( **mi** _,_ **Label** ( **mi** ) _,_ **lt** ) 

11 

_Array 32 (2026) 101329_ 

_M. Habba et al.                                                                                                                                                                                                                                 Array_ 



<!-- Start of picture text -->
FINAL RENAMING RESULTS - CHANGED LABELS ONLY<br>Element_Type Model Original_Label Target_Label<br>Pool A Learner Student<br>Pool B Provider Training Provider<br>Lane B Instructor Trainer<br>Message A Invoice Invoice for Goods<br>Message B Invoice Invoice for Services<br>Message A w Curriculum Vitae<br>Data A cv Curriculum Vitae<br>Data A Learner Student<br>Data B Learners Student<br>Data A Invoice Invoice for Goods<br>Data B Invoice Invoice for Services<br>Task A Display CV View CV<br>Task B View the Learner's Curriculum Vitae View Cv<br>Task A Searrch Learner Search Learner<br>Task c Find Student Search Learner<br>Task A Display Learner Display<br>Task c Display Student Display<br>Task Cc Edit Deatils of the Report Edit Details of the Report<br><!-- End of picture text -->

**Fig. 11.** Renaming results. 

If an isolated data **_di_** and a message **_mi_** in the same BPMN model share the same original label, the data element is renamed using the final target label determined for the message element: 

**IsolatedElement** ( **di** _,_ **Mi** ) ∧ **Data** ( **di** _,_ **Mi** ) 

- ∧ **Message** ( **mi** _,_ **SourcePi** _,_ **TargetPi** _,_ **Mi** ) ∧ **SameLabel** ( **di** _,_ **mi** ) 

- ∧ **TargetLabel** ( **mi** _, lt_ ) ⇒ **Rename** ( **di** _,_ **Label** ( **di** ) _,_ **lt** ) 

## **5. Experimental evaluation** 

## _5.1. Experimental setup_ 

To evaluate the proposed approach, we conduct experiments using Llama 3.1:8B through Ollama and Python. Llama 3.1:8B is run locally with a temperature of 0, a fixed seed of 42, and a context window of 4096 tokens. The LLM returns the results in JSON format. The implementation combines LLM-based comparisons with the formal rules defined in the proposed approach. Simple deterministic checks are also used to reduce unnecessary. LLM calls. The experiments are performed on a Lenovo ThinkPad X390 equipped with an Intel Core i5-8365U processor and 8 GB of RAM. 

During the experimental phase, the prompts were refined based on the observed results to make the comparison criteria clearer. For example, for task comparison, the prompt was refined to explicitly check whether the actions expressed by the task labels are synonymous before evaluating a possible paraphrase. 

As an example, the following prompt template is used for lane comparison: 

**_Compare the following two BPMN lane labels:_** 

**_Lane 1: {lane_1} Lane 2: {lane_2} Determine whether the two lanes represent the same BPMN role based on the defined relations: Identity, Inclusion, Abbreviation, Acronym, Synonymy, Morphological variation, Typographical_** 

## **_variation, Typographical error, and Paraphrase._** 

**_Return “Equivalent” when the two lane labels represent the same BPMN role based on one of these relations. Otherwise, return “NotEquivalent”._** 

## **_Return only JSON:_** 

**{"result”: “Equivalent | NotEquivalent”, “relation”: "[relation]", “justification”: “Brief explanation."}** In the prompt, the definitions presented in Section 3.1 are also provided to the LLM. 

LLMs have some limitations. Their outputs may vary depending on how the prompts are written, and some classifications may be incorrect. The settings described above help reduce this variability. The prompts are also refined to make the comparison criteria clearer. Finally, the LLM results are combined with the defined formal rules to determine the final results. 

During the experimental implementation, ChatGPT (OpenAI) was used to implement some of the specifications defined by the authors in Python. The resulting code was reviewed and validated by the authors. 

## _5.2. BPMN model comparison_ 

For pool comparison, the input data are stored in an Excel file containing the model identifier, pool label, lanes, and tasks. The lanes and tasks associated with each pool are used as contextual information. The LLM-based process is combined with simple deterministic checks. In particular, label inclusion is detected using a lexical rule, while the LLM is used to identify the other semantic and lexical relations and to consider the structural context of the pools when needed. The returned relations are checked against the predefined relations. Equivalent pools are then grouped using the Union-Find algorithm. Each group is assigned a Group_ID, so that pools connected through multiple equivalence relations can be represented within the same group. Fig. 6 shows the comparison table for BPMN pools. 

As shown in Fig. 6, the pools “Learner” (Model A) and “Student” 

12 

_Array 32 (2026) 101329_ 

_M. Habba et al.                                                                                                                                                                                                                                 Array_ 



<!-- Start of picture text -->
ADDITIONAL LABEL PROPAGATION RESULTS<br>Model Original Task LLM Target CorrespondingObject Data Target Final Target<br>A Display Learner _ Display Learner Student Display Student<br>A Save Invoice Invoice Invoice for Goods Save Invoice for Goods<br>A Send Invoice Invoice Invoice for Goods Send Invoice for Goods<br>A Display Learner _ Display Learner Student Display Student<br>C Display Student Display Student Student Display Student<br>C Display Student Display Student Student Display Student<br><!-- End of picture text -->

**Fig. 12.** Label propagation results. 

(Model C) are classified as equivalent because the labels are synonymous. These pools are grouped together in G1. Then, the pools “Training Provider” (Model A) and “Provider” (Model B) are identified as equivalent because the label “Provider” is included in “Training Provider”, and the contexts of the two pools, represented by their lanes and tasks, indicate that they refer to the same business participant. These pools are grouped together in G2. On the other hand, the pools “Supplier” and “Certification Organization” are classified as isolated elements because no equivalent or homonymous pools are identified in the other BPMN models. Their labels and contexts do not present sufficient semantic similarity with any other pool. 

For lane comparison, the lane labels are compared while taking into account the equivalence of their corresponding pools according to rule 3 and rule 4. Fig. 7 shows the comparison results for BPMN lanes. The lanes “Assistant” (Model A) and “Assistant” (Model B) are classified as equivalent because their labels are identical and their corresponding pools are equivalent. Then, the lanes “Trainer” (Model A) and “Instructor” (Model B) are identified as equivalent because their labels are synonymous and their corresponding pools are equivalent. On the other hand, the lanes “Assessment Coordinator” and “Evaluator” (Model C) are classified as isolated elements because no equivalent or homonymous lanes are identified in the other BPMN models. 

For message comparison, the message labels are compared according to rule 5 and rule 6. These rules also consider the equivalence of their source and target pools. Fig. 8 shows the comparison results for messages. The messages “Invoice” (Model A) and “Invoice” (Model B) are classified as homonymous because their labels are identical but their connected pools are not equivalent. On the other hand, the messages “CV” (Model A), “Purchase Order” (Model B), “Assessment Request” (Model C), and “Certificate” (Model C) are classified as isolated elements because no equivalent or homonymous messages are identified in the other BPMN models. 

For data comparison, the data labels are compared according to rule 7 and rule 8. Fig. 9 shows the comparison results for data. The data “CV” (Model A) and “Curriculum Vitae” (Model B) are classified as equivalent because “CV” is an abbreviation of “Curriculum Vitae”. Then, the data “Learner” (Model A) and “Learners” (Model B) are identified as equivalent because their labels present a morphological variation. The data “Learner” (Model A) and “Student” (Model C), as well as “Learners” (Model B) and “Student” (Model C), are also classified as equivalent because their labels are synonymous. On the other hand, the data “Invoice” (Model A) and “Invoice” (Model B) are classified as homonymous because they are associated with homonymous messages. Finally, the data “Registration” (Model A), “Purchase Order” (Model B), “Report” (Model C), and “Certificate” (Model C) are classified as isolated elements because no equivalent or homonymous data are identified in the other BPMN models. 

For task comparison, the task labels are compared according to rule 10 and rule 11. Fig. 10 shows the comparison results for tasks. The tasks “Display CV” (Model A) and “View the Learner's Curriculum Vitae” (Model B) are classified as equivalent because their labels are 

paraphrases and the conditions of rule 10 are satisfied. The tasks “Searrch Learner” (Model A) and “Search Learner” (Model B) are also classified as equivalent because the difference between their labels is a typographical error. Then, the tasks “Searrch Learner” (Model A) and “Find Student” (Model C), “Display Learner” (Model A) and “Display Student” (Model C), and “Search Learner” (Model B) and “Find Student” (Model C) are classified as equivalent because their labels are paraphrases and the conditions of rule 10 are satisfied. 

## _5.3. BPMN model renaming_ 

For the renaming experiment, the input data are stored in an Excel file containing the results of the comparison experiment. The predefined renaming guidelines presented in Table 3 are included in the prompts and used by the LLM to determine the target labels. Equivalent pools belonging to the same group are processed together. The LLM selects one target label for the entire group. For homonymous elements, the LLM generates distinct labels to distinguish their meanings. For homonymous messages, the source and target pools are also provided as context. For isolated elements, the original label is preserved if it is correct. Typographical or formatting errors are corrected when necessary. Previously assigned target labels are also considered to keep the labels consistent. If the same label in the same BPMN model has already been renamed, its target label is reused. The LLM returns the target label and a short justification in JSON format. 

As shown in Fig. 11, “Learner” and “Student” are renamed “Student”. Similarly, “Training Provider” and “Provider” are renamed “Training Provider”. For lanes, “Instructor” is renamed “Trainer”. For messages, the homonymous labels “Invoice” are renamed “Invoice for Goods” in Model A and “Invoice for Services” in Model B. The same target labels are used for the corresponding data elements. “CV” is also renamed “Curriculum Vitae” for both the message and the data element in Model A. For tasks, “Display CV” and “View the Learner's Curriculum Vitae” are renamed “View CV”. “Searrch Learner” and “Find Student” are renamed “Search Learner”. Finally, “Edit Deatils of the Report” is corrected to “Edit Details of the Report”. However, two task renaming results are not correct. “Display Learner” and “Display Student” are both renamed “Display”. In these two cases, the target label removes the corresponding object from the task label. 

## _5.4. Evaluation results_ 

The results were manually evaluated using a ground truth established for the compared pairs. The approach correctly identified the equivalent, homonymous, and isolated elements. However, one difference was found in the heterogeneity categories. For the task pair “Searrch Learner” and “Find Student”, the approach identified a paraphrase, while the ground truth indicates both a typographical error and a paraphrase. 

The renaming results were also evaluated using manually established ground truth. The evaluation is based on the target labels generated 

13 

_Array 32 (2026) 101329_ 

_M. Habba et al._ 

during the renaming process, without counting repeated occurrences of the same element label separately. Among the 16 target labels, 14 were considered correct and 2 were considered incorrect. This gives a renaming accuracy of 87.50%. The two incorrect results are “Display Learner” and “Display Student”, which were both renamed “Display”. In these cases, the corresponding object was removed from the task label. 

## **6. Additional label propagation** 

Based on the previous experiments, the LLM and the defined rules allow the BPMN models to be compared and harmonized. Target labels are assigned to the BPMN elements during the renaming process. As an additional step, renamed data labels can also be propagated to task labels based on their corresponding objects. 

This step can be useful if the harmonized model will later be compared with other BPMN models. It keeps the labels consistent. If no further comparison is planned, this step can be omitted. 

This propagation does not require an additional LLM call. It can be performed directly using the information already identified and stored during the previous steps. For tasks whose corresponding object is obtained from the direct object rather than from input or output data, the corresponding data target label can be used to update the task label. Moreover, if the modified task belongs to an equivalence group, the new label is also propagated to the other tasks in the same group to keep their labels consistent. If a corresponding object is associated with a renamed data element, the target label of this data element can be used to update the task label. 

The additional label propagation is implemented as a deterministic step without an LLM call. It uses the results obtained from the previous comparison and renaming steps. Fig. 12 shows the results of this propagation. 

In Model A, one of the two “Display Learner” tasks has no associated input or output data, and its corresponding object “Learner” is obtained from the direct object. During the renaming process, the LLM renamed this task “Display”. Since the data element “Learner” is renamed “Student”, the additional label propagation updates the task label to “Display Student”. Similarly, “Save Invoice” and “Send Invoice” are updated to “Save Invoice for Goods” and “Send Invoice for Goods”, based on the target label “Invoice for Goods” assigned to the data element “Invoice”. Moreover, since “Display Learner” and “Display Student” belong to the same equivalence group, the new label “Display Student” is propagated to the other tasks in the group. As a result, all tasks in this equivalence group receive the final label “Display Student”. 

## **7. Conclusion** 

In this paper, we propose an LLM-based approach for comparing and harmonizing BPMN models developed independently by different partners, teams, or departments. Such models may contain various semantic and syntactic heterogeneities, including identity, inclusion, abbreviation, acronym, synonymy, homonymy, morphological variation, typographical variation, typographical errors, and paraphrases. These heterogeneities complicate model comparison. The proposed approach combines LLM-based semantic analysis with formal comparison rules to determine equivalent, homonymous, and isolated elements. This helps construct a comparison table. Then, the LLM uses predefined renaming guidelines to harmonize the labels of the elements. As a result, a set of homogeneous BPMN models is obtained. The experimental results show that the proposed approach can identify semantic correspondences between BPMN pools, lanes, messages, data, and tasks. It can also distinguish equivalent, homonymous, and isolated elements. The renaming process was implemented and evaluated, with a renaming accuracy of 87.50%. These results show that combining LLMs with formal rules can support BPMN model comparison and harmonization. Additional label propagation was also implemented as a deterministic step to improve label consistency between data and tasks and among equivalent tasks. As 

future work, we plan to evaluate the proposed approach on a larger and more diverse set of BPMN models. 

## **CRediT authorship contribution statement** 

**Maryam Habba:** Writing – review & editing, Writing – original draft, Visualization, Software, Methodology, Investigation, Data curation, Conceptualization. **Samia Benabdellah Chaouni:** Writing – review & editing, Validation, Supervision, Methodology, Conceptualization. **Kebira Azbeg:** Writing – review & editing, Validation, Supervision, Conceptualization. **Oumaima Elkhalfi:** Writing – review & editing, Investigation. 

## **Declaration of generative AI and AI-assisted technologies in the manuscript preparation process** 

During the preparation of this work, the authors used ChatGPT (OpenAI) for language refinement and editing assistance. The authors reviewed and edited the output as needed and take full responsibility for the content of the published article. 

## **Declaration of competing interest** 

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper. 

## **Data availability** 

Data will be made available on request. 

## **References** 

- [1] Kourani H, et al. Leveraging large language models for enhanced process model comprehension. Decis Support Syst 2026;200:114563. https://doi.org/10.1016/j. dss.2025.114563. janv. 

- [2] Habba M, Fredj M, , et alBenabdellah Chaouni S. Alignment between business requirement, business process, and software system: a systematic literature review. J Eng 2019;2019(1):6918105. https://doi.org/10.1155/2019/6918105. 

- [3] Hartani NH, Haron N, , et alTajuddin NII. The impact of strategic alignment on the sustainable competitive advantages: mediating role of it implementation success and it managerial resource 2021;13(1). 

- [4] Kearns GS, , et alLederer AL. The effect of strategic alignment on the use of IS-based resources for competitive advantage. J Strateg Inf Syst d´ec. 2000;9(4):265–93. https://doi.org/10.1016/S0963-8687(00)00049-4. 

- [5] Chan YE, Huff SL, Barclay DW, , et alCopeland DG. Business strategic orientation, information systems strategic orientation, and strategic alignment. Inf Syst Res juin 1997;8(2):125–50. https://doi.org/10.1287/isre.8.2.125. 

- [6] Chan YE, , et alReich BH. IT alignment: what have we learned? J Inf Technol d´ec. 2007;22(4):297–315. https://doi.org/10.1057/palgrave.jit.2000109. 

- [7] Social dimensions of office automation. In: Advances in computers, vol. 25. Elsevier; 1986. p. 335–404. https://doi.org/10.1016/S0065-2458(08)60477-5. 

- [8] Mowshowitz A. Virtual organization: a vision of management in the information age. Inf Soc oct. 1994;10(4):267–88. https://doi.org/10.1080/ 01972243.1994.9960172. 

- [9] Mowshowitz A. Virtual organization. Commun ACM 1997;40(9):30–7. 

- [10] Aldoseri A, Al-Khalifa KN, , et alHamouda AM. Re-Thinking data strategy and integration for artificial intelligence: concepts, opportunities, and challenges. Appl Sci juin 2023;13(12):7082. https://doi.org/10.3390/app13127082. 

- [11] Wang S, Fu Y, Zhang W, Fernandez C, , et alBlaabjerg F. Review on improved neural network algorithms for battery state of energy estimation in smart grids. Renew Sustain Energy Rev mai 2026;231:116797. https://doi.org/10.1016/j. rser.2026.116797. 

- [12] Shen J, et al. Lightweight semantic feature extraction model with direction awareness for aerial traffic object detection. IEEE Trans Intell Transport Syst 2026; 27(4):4569–86. https://doi.org/10.1109/TITS.2025.3642410. avr. 

- [13] Janiesch C, Zschech P, , et alHeinrich K. Machine learning and deep learning. Electron Mark sept. 2021;31(3):685–95. https://doi.org/10.1007/s12525-02100475-2. 

- [14] B. Min et al., « Recent advances in natural language processing via large pretrained language models: a survey », 1 novembre 2021, arXiv: arXiv:2111.01243. doi: 10.48550/arXiv.2111.01243. 

- [15] Devlin J, Chang M-W, Lee K, , et alToutanova K. BERT: pre-training of deep bidirectional transformers for language understanding. mai 2019. p. 24. https:// doi.org/10.48550/arXiv.1810.04805. _arXiv_ : arXiv:1810.04805. 

14 

_Array 32 (2026) 101329_ 

_M. Habba et al._ 

- [16] N. Reimers et I. Gurevych, « Sentence-BERT: sentence embeddings using siamese BERT-networks », 27 août 2019, ar _Xiv_ : arXiv:1908.10084. doi: 10.48550/ arXiv.1908.10084. 

- [17] S. Minaee et al., « Large language models: a survey », 23 Mars 2025, _arXiv_ : arXiv: 2402.06196. doi: 10.48550/arXiv.2402.06196. 

- [18] M. Freestone et S. K. K. Santu, « word embeddings revisited: do LLMs offer something new? ». 

- [19] Y. Mahajan, M. Freestone, N. Bansal, S. Aakur, et S. K. K. Santu, « Revisiting word embeddings in the LLM Era », 1 mars 2025, _arXiv_ : arXiv:2402.11094. doi: 10.48550/arXiv.2402.11094. 

- [20] L. Feng, H. Li, et C. J. Zhang, « Prompt-Matcher: leveraging large models to reduce uncertainty in schema matching results », 6 mars 2025, arXiv: arXiv:2408.14507. doi: 10.48550/arXiv.2408.14507. 

- [21] A. Grattafiori et al., « The Llama 3 herd of models », 23 novembre 2024, _arXiv_ : arXiv:2407.21783. doi: 10.48550/arXiv.2407.21783. 

- [22] Habba M, Chaouni SB, , et alFredj M. Aligning software system level with business process level through model-driven architecture. Int J Adv Comput Sci Appl 2021; 12(10). https://doi.org/10.14569/IJACSA.2021.0121020. 

- [23] Habba M, , et alBenabdellah Chaouni S. Using an SBP2CD tool to derive a UML class diagram from a set of BPMN models. In: Proceedings of the 2024 13th international conference on software and computer applications, in ICSCA ’24. New York, NY, USA: Association for Computing Machinery; mai 2024. p. 62–9. https://doi.org/10.1145/3651781.3651791. 

- [24] Duran F, , et alSalaün G. ´ « Semantic comparison of business process models assisted by syntactic matching. Inf Software Technol juill. 2026;195:108128. https://doi. org/10.1016/j.infsof.2026.108128. 

- [25] A graph-based method for merging business process models by considering semantic similarity. Int J Intell Eng Syst 2023;16(2):166–75. https://doi.org/ 10.22266/ijies2023.0430.14. f´evr. 

- [26] Kbaier W, , et alGhannouchi SA. « detection of similarity between business process models with the integration of semantics in similarity measures. In: Abraham A, Pllana S, Casalino G, Ma K, Bajaj A, editors. Intelligent systems design and applications. Cham: Springer Nature Switzerland; 2023. p. 17–29. https://doi.org/ 10.1007/978-3-031-35510-3_3. 

- [27] Chaouni SB, Habba M, , et alFredj M. Alignment of software system level with business process level: resolving syntactic and semantic conflicts. Int J Adv Comput Sci Appl 2022;13(7). https://doi.org/10.14569/IJACSA.2022.0130733. 

- [28] Brdjanin D, Vukotic A, Banjac G, Banjac D, , et alMaric S. Automatic derivation of conceptual database model from a set of business process models. In: 2020 international conference on INnovations in intelligent SysTems and applications (INISTA). IEEE; 2020. p. 1–8. 

- [29] Bunk S, Pittke F, , et alMendling J. Aligning process model terminology with hypernym relations », in data-driven process discovery and analysis. In: Ceravolo P, Rinderle-Ma S, editors. Lecture notes in business information processing, vol. 244. Cham: Springer International Publishing; 2017. p. 105–23. https://doi.org/10.1007/978-3-319-53435-0_5. vol. 244. 

- [30] Cruz EF, Machado RJ, , et alSantos MY. Deriving a data model from a set of interrelated business process models. ICEIS 2015;(2):49–59. 

15 

