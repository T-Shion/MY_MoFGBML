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
public final class ErrorRate <S extends PittsburghSolution<?>>{

	public ErrorRate() {}

	/**
	 * 識別不能ルールは誤識別として処理
	 * @param solution
	 * @param train
	 * @return
	 */
	public double function(S solution, DataSet<?> train) {
		// Classification
		//エラーパターン数
		int numberOfErrorPatterns = 0;

		String attributeId = new NumberOfWinner<S>().getAttributeId();//ミシガンルールの勝利数
		String attributeIdFitness = new NumberOfClassifierPatterns<S>().getAttributeId();//正しく識別されたパターン数
		for(MichiganSolution<?> michiganSolution: solution.getVariables()) {
			michiganSolution.setAttribute(attributeId, 0);//全てのミシガンルールの勝利数を0にセットする
			michiganSolution.setAttribute(attributeIdFitness, 0);//全てのミシガンルールの正しく識別されたパターン数を0にセットする
		}

		ArrayList<Pattern<?>> erroredPatterns = new ArrayList<Pattern<?>>();
		for(int i = 0; i < train.getDataSize(); i++) {//データサイズ分
			Pattern<?> pattern = train.getPattern(i);//i番目のパターンを得る
			MichiganSolution<?> winnerSolution = solution.classify(pattern);//勝者となったミシガンルール

			// If output is rejected then continue next pattern.出力がNULLなら終了して次のループへ
			if(winnerSolution == null) {
				/* Add errored pattern Attribute */
				numberOfErrorPatterns++;
				erroredPatterns.add(pattern);
				continue;
			}

			int buf = (int) winnerSolution.getAttribute(attributeId);//勝利ミシガンルールの勝利数を取得
			winnerSolution.setAttribute(attributeId, buf+1);//勝利数を１増やす

			/* If a winner rule correctly classify a pattern,
			 * then the winner rule's fitness will be incremented. */
			if(!pattern.getTargetClass().equalsClassLabel(winnerSolution.getClassLabel()) ){
				numberOfErrorPatterns++;
				erroredPatterns.add(pattern);
			}else {
				int buf2 = (int) winnerSolution.getAttribute(attributeIdFitness);//正しく識別されたパターン数を取得
				winnerSolution.setAttribute(attributeIdFitness, buf2+1);//正しく識別されたパターン数を１増やす
			}
		}

		solution.setAttribute(new ErroredPatternsAttribute<S>().getAttributeId(), erroredPatterns);

		double errorRate = numberOfErrorPatterns / (double)train.getDataSize();
		return errorRate;
	}
}
