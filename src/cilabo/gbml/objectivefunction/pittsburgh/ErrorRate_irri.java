package cilabo.gbml.objectivefunction.pittsburgh;

import java.util.ArrayList;

import cilabo.data.DataSet;
import cilabo.data.pattern.Pattern;
import cilabo.gbml.solution.michiganSolution.MichiganSolution;
import cilabo.gbml.solution.pittsburghSolution.PittsburghSolution;
import cilabo.gbml.solution.util.attribute.ErroredPatternsAttribute;
import cilabo.gbml.solution.util.attribute.NumberOfClassifierPatterns;
import cilabo.gbml.solution.util.attribute.NumberOfWinner;

/**
 * 誤識別率計算評価関数
 * @author Takigawa Hiroki
 *
 * @param <S>
 */
public final class ErrorRate_irri <S extends PittsburghSolution<?>>{

	public ErrorRate_irri() {}

	/**
	 * 識別不能ルールは誤識別として処理
	 * @param solution
	 * @param train
	 * @return
	 */
	public double function(S solution, DataSet<?> train,DataSet<?> train_month) {
		// Classification
		//DataSet<Pattern_Basic> month = Input.loadTrainTestFiles_Basic_MONTH(MoFGBML_Basic_CommandLineArgs.trainFile, MoFGBML_Basic_CommandLineArgs.testFile);

		String attributeId = new NumberOfWinner<S>().getAttributeId();
		String attributeIdFitness = new NumberOfClassifierPatterns<S>().getAttributeId();
		for(MichiganSolution<?> michiganSolution: solution.getVariables()) {
			michiganSolution.setAttribute(attributeId, 0);
			michiganSolution.setAttribute(attributeIdFitness, 0);
		}
		//灌漑期のサイズ数とエラー数
		double numberOfIrrigationSize = 0;
		double numberOfErrorIrrigation = 0;
		
		ArrayList<Pattern<?>> erroredPatterns = new ArrayList<Pattern<?>>();
		for(int i = 0; i < train.getDataSize(); i++) {//データサイズ分
			Pattern<?> pattern = train.getPattern(i);//i番目のパターンを得る
			Pattern<?> pattern_M = train_month.getPattern(i);
			MichiganSolution<?> winnerSolution_irri = solution.classify(pattern);//勝者となったミシガンルール
			
			if(winnerSolution_irri == null) {
				/* Add errored pattern Attribute */
				erroredPatterns.add(pattern);
			}else {
				int buf = (int) winnerSolution_irri.getAttribute(attributeId);
				winnerSolution_irri.setAttribute(attributeId, buf+1);
			/* If a winner rule correctly classify a pattern,
			 * then the winner rule's fitness will be incremented. */
				if(!pattern.getTargetClass().equalsClassLabel(
					winnerSolution_irri.getClassLabel()) ){
					erroredPatterns.add(pattern);
				}else {
					int buf2 = (int) winnerSolution_irri.getAttribute(attributeIdFitness);
					winnerSolution_irri.setAttribute(attributeIdFitness, buf2+1);
				}
			}
			//灌漑期の場合分け
			if ( pattern_M.getAttributeValue(0) == -1.0 ) {// -1.0 pattern_M.getAttributeValue(0) == -5.0 || pattern_M.getAttributeValue(0) == -6.0 || pattern_M.getAttributeValue(0) == -7.0 || pattern_M.getAttributeValue(0 )== -8.0 || pattern_M.getAttributeValue(0) == -9.0
				numberOfIrrigationSize++;
				if(winnerSolution_irri != null) {
				/* If a winner rule correctly classify a pattern,
				 * then the winner rule's fitness will be incremented. */
					 if(!pattern.getTargetClass().equalsClassLabel(winnerSolution_irri.getClassLabel()) ){
							 numberOfErrorIrrigation++;
					}
				}else {
					 numberOfErrorIrrigation++;
				}
			}
		}

		solution.setAttribute(new ErroredPatternsAttribute<S>().getAttributeId(), erroredPatterns);

		double errorRate = numberOfErrorIrrigation / numberOfIrrigationSize;
		return errorRate;
	}
}
