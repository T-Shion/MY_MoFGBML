package cilabo.gbml.objectivefunction.pittsburgh;

import cilabo.data.DataSet;
import cilabo.data.pattern.Pattern;
import cilabo.gbml.solution.michiganSolution.MichiganSolution;
import cilabo.gbml.solution.pittsburghSolution.PittsburghSolution;
/**
 * 誤識別率計算評価関数
 * @author Takigawa Hiroki
 *
 * @param <S>
 */
public final class ErrorRate_nonirri <S extends PittsburghSolution<?>>{

	public ErrorRate_nonirri() {}

	/**
	 * 識別不能ルールは誤識別として処理
	 * @param solution
	 * @param train
	 * @return
	 */
	public double function(S solution, DataSet<?> train,DataSet<?> train_month) {
		//DataSet<Pattern_Basic> month = Input.loadTrainTestFiles_Basic_MONTH(MoFGBML_Basic_CommandLineArgs.trainFile, MoFGBML_Basic_CommandLineArgs.testFile);
		
		//灌漑期のサイズ数とエラー数
		double numberOfnonIrrigationSize = 0;
		double numberOfErrornonIrrigation = 0;
		
		for(int i = 0; i < train.getDataSize(); i++) {//データサイズ分
			Pattern<?> pattern = train.getPattern(i);//i番目のパターンを得る
			Pattern<?> pattern_M = train_month.getPattern(i);
			
			if ( pattern_M.getAttributeValue(0) == -2.0 ) {//-2.0 pattern_M.getAttributeValue(0) == - 1.0|| pattern_M.getAttributeValue(0) == -2.0 || pattern_M.getAttributeValue(0) == -3.0 || pattern_M.getAttributeValue(0 )== -4.0 || pattern_M.getAttributeValue(0) == -10.0 || pattern_M.getAttributeValue(0) == -11.0 || pattern_M.getAttributeValue(0) == -12.0
				MichiganSolution<?> winnerSolution_nonirri = solution.classify(pattern);//勝者となったミシガンルール
				
				numberOfnonIrrigationSize++;
				
				// If output is rejected then continue next pattern.出力がNULLなら終了して次のループへ
				if(winnerSolution_nonirri == null) {
					/* Add errored pattern Attribute */
					 numberOfErrornonIrrigation++;
					continue;
				}
				/* If a winner rule correctly classify a pattern,
				 * then the winner rule's fitness will be incremented. */
				if(!pattern.getTargetClass().equalsClassLabel(
						winnerSolution_nonirri.getClassLabel()) ){
					numberOfErrornonIrrigation++;
				}
			}
		}

		double errorRate = numberOfErrornonIrrigation / numberOfnonIrrigationSize;
		return errorRate;
	}
}
