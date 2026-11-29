Ragavan K\
School of Computer Science and Engineering\
Vellore Institute of Technology\
Vellore 632014, Tamil Nadu, India\
ragavan.k@vit.ac.in

To the Editor, *Critical Care*

**Re: Submission of a Research article, "Hospital change versus ICU-unit change in the transport of sepsis early-warning models: a two-hospital crossed case study"**

Dear Editor,

On behalf of my co-author, P. N. Bhargav Teja, I am pleased to submit the above manuscript for consideration as a Research article in *Critical Care*.

Sepsis early-warning models often lose discrimination when they are moved to another hospital. A hospital considering an imported model usually cannot tell whether that loss comes from different patients or from the hospital itself: how it measures, documents and labels. Standard case-mix methods cannot answer this when hospitals are almost perfectly distinguishable in their data.

We crossed hospital with ICU unit in the open PhysioNet/Computing in Cardiology Challenge 2019 data. This let us compare, for the same target unit, a model trained in another unit of the same hospital with a model trained in the same unit of the other hospital. The primary analysis was specified and its code frozen before the held-out test data were used. On test data, the hospital change cost more discrimination than the ICU-unit change, by 0.063 AUROC for logistic regression and 0.026 for gradient boosting.

We report the limits of this finding in full. The excess depended on how the logistic-regression model was specified. For gradient boosting it did not survive study-wide multiplicity correction or restriction to pre-onset hours, and a within-hospital length-of-stay split cost more than the hospital change. With two hospitals, the excess cannot be separated from the larger size of between-hospital data shift. Unlabelled data fixes and label-free performance estimates did not help.

The practical message for intensive care clinicians is direct. Good performance of an imported model across the units of its home hospital does not predict its performance in a new hospital. How the loss shows up (more alerts, lower positive predictive value or lower sensitivity) depends on how the alert threshold is carried over. Local labelled evaluation, including calibration and alert rates at the intended threshold, remains necessary.

The manuscript has not been published and is not under consideration elsewhere. Both authors have read and approved the submitted version. The study used only publicly available, de-identified data. The authors declare no competing interests, and the work received no specific funding. Artificial intelligence tools assisted in the preparation of the work, and all content was reviewed and verified by the authors, as stated in the manuscript.

Thank you for considering our manuscript.

Yours sincerely,

Ragavan K (corresponding author)\
School of Computer Science and Engineering, Vellore Institute of Technology, Vellore 632014, Tamil Nadu, India\
ragavan.k@vit.ac.in
