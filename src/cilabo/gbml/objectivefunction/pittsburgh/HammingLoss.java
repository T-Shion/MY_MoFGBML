package cilabo.gbml.objectivefunction.pittsburgh;

import java.util.ArrayList;
import java.util.Objects;

import cilabo.data.DataSet;
import cilabo.data.pattern.Pattern;
import cilabo.fuzzy.rule.consequent.classLabel.ClassLabel;
import cilabo.fuzzy.rule.consequent.classLabel.impl.ClassLabel_Multi;
import cilabo.gbml.solution.michiganSolution.MichiganSolution;
import cilabo.gbml.solution.pittsburghSolution.PittsburghSolution;
import cilabo.gbml.solution.util.attribute.ErroredPatternsAttribute;
import cilabo.gbml.solution.util.attribute.NumberOfClassifierPatterns;
import cilabo.gbml.solution.util.attribute.NumberOfWinner;

/**
 * ハミングロス計算評価関数
 * 
 * @param <S>
 */
public final class HammingLoss <S extends PittsburghSolution<?>> {

	public HammingLoss() {}

	/**
	 * 識別不能ルールは全ラベル誤識別（最悪値）として処理
	 * @param solution
	 * @param train
	 * @return
	 */
	public double function(S solution, DataSet<?> train) {
		int totalLabels = train.getCnum(); // ラベル数 L
		int totalDataSize = train.getDataSize(); // データ数 N
		int totalErrorCount = 0; // 不一致ラベルの総数

		String attributeId = new NumberOfWinner<S>().getAttributeId(); // ミシガンルールの勝利数
		String attributeIdFitness = new NumberOfClassifierPatterns<S>().getAttributeId(); // 正しく識別されたパターン数
		for(MichiganSolution<?> michiganSolution: solution.getVariables()) {
			michiganSolution.setAttribute(attributeId, 0); // 全てのミシガンルールの勝利数を0にセットする
			michiganSolution.setAttribute(attributeIdFitness, 0); // 全てのミシガンルールの正しく識別されたパターン数を0にセットする
		}

		ArrayList<Pattern<?>> erroredPatterns = new ArrayList<Pattern<?>>();
		for(int i = 0; i < totalDataSize; i++) {
			Pattern<?> pattern = train.getPattern(i);
			MichiganSolution<?> winnerSolution = solution.classify(pattern);

			// 識別不能の場合はすべてのラベルを誤識別とする
			if(winnerSolution == null) {
				totalErrorCount += totalLabels;
				erroredPatterns.add(pattern);
				continue;
			}

			int buf = (int) winnerSolution.getAttribute(attributeId); // 勝利ミシガンルールの勝利数を取得
			winnerSolution.setAttribute(attributeId, buf+1); // 勝利数を1増やす

			ClassLabel<?> target = pattern.getTargetClass();
			ClassLabel<?> pred = winnerSolution.getClassLabel();

			if (target instanceof ClassLabel_Multi && pred instanceof ClassLabel_Multi) {
				ClassLabel_Multi targetMulti = (ClassLabel_Multi) target;
				ClassLabel_Multi predMulti = (ClassLabel_Multi) pred;
				int patternErrors = 0;
				for(int l = 0; l < totalLabels; l++) {
					if(!targetMulti.getClassLabel(l).equals(predMulti.getClassLabel(l))) {
						patternErrors++;
					}
				}
				totalErrorCount += patternErrors;
				if(patternErrors > 0) {
					erroredPatterns.add(pattern);
				} else {
					int buf2 = (int) winnerSolution.getAttribute(attributeIdFitness); // 正しく識別されたパターン数を取得
					winnerSolution.setAttribute(attributeIdFitness, buf2+1); // 正しく識別されたパターン数を1増やす
				}
			} else {
				// マルチクラス（シングルラベル）等に対するフォールバック
				if(!target.equalsClassLabel(pred)) {
					totalErrorCount += 1;
					erroredPatterns.add(pattern);
				} else {
					int buf2 = (int) winnerSolution.getAttribute(attributeIdFitness);
					winnerSolution.setAttribute(attributeIdFitness, buf2+1);
				}
			}
		}

		solution.setAttribute(new ErroredPatternsAttribute<S>().getAttributeId(), erroredPatterns);

		double hammingLoss = totalErrorCount / (double)(totalDataSize * totalLabels);
		return hammingLoss;
	}
}
