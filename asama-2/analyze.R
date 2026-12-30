# Reproducible base-R analysis. Run from phase2 project folder.
options(stringsAsFactors=FALSE, scipen=8)
runs <- read.csv("outputs/run_summary.csv")
poses <- read.csv("outputs/pose_metrics.csv")
arms <- c("3KB0_A8S_q-1","3KB0_A8S_q0","3KDI_A8S_q-1","3KDI_A8S_q0","3NS2_PYV_q0")
labels <- c("3KB0 ABA(-)","3KB0 ABA(0)","3KDI ABA(-)","3KDI ABA(0)","3NS2 PYV(0)")
colors <- c("#106A75","#78BDC2","#6C4B9B","#B4A2D7","#CC713B")
stopifnot(nrow(runs)==20, nrow(poses)==sum(runs$n_poses), all(table(runs$arm)==4L),
          all(poses$rmsd_A>=0), all(poses$jaccard_4A>=0 & poses$jaccard_4A<=1),
          length(unique(paste(runs$arm,runs$seed)))==20, all(poses$rank>=1))
dir.create("r-results",showWarnings=FALSE); dir.create("figures",showWarnings=FALSE)
med <- function(x) median(x)
summary <- do.call(rbind,lapply(seq_along(arms),function(i){
 a <- arms[i]; x <- runs[runs$arm==a,]; ci <- binom.test(sum(x$rmsd_top1_A<=2),nrow(x))$conf.int
 data.frame(arm=a,n=nrow(x),top1_success=sum(x$rmsd_top1_A<=2),any_success=sum(x$rmsd_best_A<=2),
   top1_ci95_low=ci[1],top1_ci95_high=ci[2],median_top1_A=med(x$rmsd_top1_A),
   median_best_A=med(x$rmsd_best_A),iqr_top1_A=IQR(x$rmsd_top1_A),min_top1=min(x$rmsd_top1_A),
   max_top1=max(x$rmsd_top1_A),median_score=med(x$score_top1),median_contact_jaccard=med(x$jaccard_top1),
   median_seconds=med(x$seconds),poses=sum(x$n_poses))
}))
write.csv(summary,"r-results/arm-summary.csv",row.names=FALSE)
paired <- do.call(rbind,lapply(c("3KB0","3KDI"),function(pdb){
 x <- runs[runs$pdb==pdb & runs$charge==-1,]; y <- runs[runs$pdb==pdb & runs$charge==0,]
 m <- merge(x,y,by="seed",suffixes=c("_anion","_neutral"))
 data.frame(pdb=pdb,seed=m$seed,rmsd_delta_neutral_minus_anion=m$rmsd_top1_A_neutral-m$rmsd_top1_A_anion,
            score_delta_neutral_minus_anion=m$score_top1_neutral-m$score_top1_anion,
            contact_delta_neutral_minus_anion=m$jaccard_top1_neutral-m$jaccard_top1_anion)
}))
write.csv(paired,"r-results/charge-paired.csv",row.names=FALSE)
write.csv(aggregate(cbind(rmsd_delta_neutral_minus_anion,score_delta_neutral_minus_anion,contact_delta_neutral_minus_anion)~pdb,paired,median),"r-results/charge-median.csv",row.names=FALSE)
# Distinguish top-ranked prediction from the best geometry among recorded poses.
svg("figures/rmsd.svg",width=10,height=6,bg="white",family="sans")
par(mar=c(6,5,3,1),las=1)
plot(0,0,type="n",xlim=c(0.5,5.5),ylim=c(0,max(runs$rmsd_top1_A,runs$rmsd_best_A)*1.10),xaxt="n",xlab="",ylab="RMSD (Angstrom)",main="Kristal poza dönüş: ilk sıra ve en iyi geometri")
axis(1,at=1:5,labels=labels,las=2,cex.axis=.85);abline(h=2,lty=2,col="#C73B47",lwd=2)
for(i in 1:5){
 x <- runs[runs$arm==arms[i],]; offsets<-seq(-.18,.18,length.out=nrow(x)); for(j in seq_len(nrow(x))){
 segments(i+offsets[j],x$rmsd_best_A[j],i+offsets[j],x$rmsd_top1_A[j],col=adjustcolor(colors[i],.6),lwd=1.5)
 }
 points(i+offsets,x$rmsd_top1_A,pch=16,col=colors[i],cex=1.2); points(i+offsets,x$rmsd_best_A,pch=1,col=colors[i],lwd=1.5,cex=1.2)
}
legend("topleft",c("İlk sıra","En iyi geometri","2 Å eşiği"),pch=c(16,1,NA),lty=c(NA,NA,2),col=c("#303A40","#303A40","#C73B47"),bty="n",cex=.85)
dev.off()
svg("figures/score-vs-rmsd.svg",width=10,height=6,bg="white",family="sans")
par(mar=c(5,5,3,1),las=1)
plot(poses$score,poses$rmsd_A,type="n",xlab="Vina skoru (kcal/mol, model tahmini)",ylab="Kristale RMSD (Angstrom)",main="Poz skoru ve geometrik hata aynı ölçüt değildir")
abline(h=2,col="#C73B47",lty=2,lwd=1.5)
for(i in 1:5){x<-poses[poses$arm==arms[i],];points(x$score,x$rmsd_A,col=adjustcolor(colors[i],.65),pch=ifelse(x$rank==1,16,1),cex=ifelse(x$rank==1,1.4,.7))}
legend("topright",labels,pch=16,col=colors,bty="n",cex=.8);dev.off()
svg("figures/contact-jaccard.svg",width=10,height=6,bg="white",family="sans")
par(mar=c(6,5,3,1),las=1)
boxplot(jaccard_top1~factor(arm,levels=arms),data=runs,names=labels,col=colors,ylim=c(0,1),las=2,
        ylab="Temas Jaccard (4 Å)",main="İlk sıradaki pozların kristal temas örtüşmesi",outline=FALSE)
stripchart(jaccard_top1~factor(arm,levels=arms),data=runs,vertical=TRUE,method="jitter",pch=16,col="#18262B",add=TRUE,cex=.9);dev.off()
# Per-residue contact consistency; aggregate per arm; reference contacts and observed top1
contact_rows <- list()
for(i in seq_along(arms)){
 x<-poses[poses$arm==arms[i] & poses$rank==1,]; ref<-strsplit(x$reference_contacts[1],";",fixed=TRUE)[[1]]
 obs<-strsplit(x$contacts,";",fixed=TRUE); union<-sort(unique(c(ref,unlist(obs))))
 contact_rows[[i]]<-data.frame(arm=arms[i],residue=union,crystal=union %in% ref,
    top1_frequency=sapply(union,function(r)mean(sapply(obs,function(v) r %in% v))))
}
write.csv(do.call(rbind,contact_rows),"r-results/contact-frequency.csv",row.names=FALSE)
capture.output(sessionInfo(),file="r-results/R-session.txt")
print(summary,row.names=FALSE)
print(paired,row.names=FALSE)
if(file.exists("outputs/seed11-projections.csv")){
 proj<-read.csv("outputs/seed11-projections.csv"); bonds<-read.csv("outputs/projection-bonds.csv")
 svg("figures/seed11-real-poses.svg",width=12,height=8.2,bg="white",family="sans")
 par(mfrow=c(2,3),mar=c(3,3,3,1),oma=c(1,1,2,0),las=1)
 palette<-c(crystal="#26383B",top1="#D05226",best="#108E90")
 for(i in seq_along(arms)){
  z<-proj[proj$arm==arms[i],]; e<-bonds[bonds$arm==arms[i],]
  top<-z[z$pose=="top1",][1,]; best<-z[z$pose=="best",][1,]
  plot(z$x,z$y,type="n",asp=1,xlab="PC1 (Å)",ylab="PC2 (Å)",main=labels[i],
    sub=sprintf("İlk RMSD %.2f Å | En iyi %.2f Å, sıra %d",top$rmsd_A,best$rmsd_A,best$rank),cex.sub=.75)
  for(name in names(palette)){
   t<-z[z$pose==name,]; x<-t$x[match(e$atom_i,t$atom_index)];y<-t$y[match(e$atom_i,t$atom_index)]
   xe<-t$x[match(e$atom_j,t$atom_index)];ye<-t$y[match(e$atom_j,t$atom_index)]
   segments(x,y,xe,ye,col=adjustcolor(palette[name],.75),lwd=2,lty=if(name=="best")2 else 1)
   points(t$x,t$y,col=palette[name],pch=if(name=="best")1 else 16,cex=.75)
  }
 }
 plot.new();legend("center",c("Kristal referans","Skora göre ilk poz","Geometrik olarak en iyi dönen poz"),col=palette,lwd=2,pch=c(16,16,1),lty=c(1,1,2),bty="n",cex=.85)
 mtext("Tohum 11: gerçek kristal ve gerçek Vina çıktıları | 2B izdüşüm (3B hizalama yok)",outer=TRUE,side=3,line=.5,cex=1.1)
 dev.off()
}
