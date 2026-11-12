% Regenerate Table 4 of PMC8786538 (BioMed Res Int 2022, 4875399) from MATLAB's default stream.
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same Mersenne Twister state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word, as Octave expects); the first
% two draws are then 0.8147 and 0.9058, MATLAB's well-known first values.
%
% A printed cell counts as reproduced when it equals the generated value rounded or truncated to
% the printed number of decimals (at least 3). The 45 cells listed in NOT are not claimed.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
first = rand(1, 2);   % check: 0.8147 0.9058 (counted among the 2,395 earlier draws)
rand(2393, 1);        % the rest of the 2,395 earlier draws, not identified

a = [0.78 0.60 0.92 0.85 0.96];          % PSO, GWO, DPE-EWA, EFO, DS-EFO
b = [0.06 0.14 0.038 0.06 0.029];
G = zeros(22, 5, 9);                     % electrode x method x subject
for s = 1:9
  for m = 1:5
    G(:, m, s) = a(m) + b(m)*rand(22, 1);
  end
end

% cells not claimed: [subject electrode method], method 1..5 as above
NOT = [1 13 2; 1 15 2; 2 2 1; 2 2 2; 2 14 5; 2 22 2; 4 1 3; 5 10 4; ...
       6 21 1; 6 21 2; 6 21 3; 6 21 4; 6 21 5; 6 22 1; 6 22 2; 6 22 3; 6 22 4; 6 22 5; ...
       8 10 4; 9 2 5; 9 16 1];
NOT = [NOT; [8*ones(11,1) (12:22)' ones(11,1)]; ...
       [8*ones(13,1) [1 3 4 5 6 7 8 10 11 12 13 15 16]' 2*ones(13,1)]];

fid = fopen('table4.csv', 'r');
fgetl(fid);                              % header
n = 0; ok = 0; listed = 0;
while true
  line = fgetl(fid);
  if ~ischar(line), break; end
  c = strsplit(strtrim(line), ',');
  s = str2double(c{1}); e = str2double(c{2});
  for m = 1:5
    t = c{2 + m};
    if any(NOT(:,1) == s & NOT(:,2) == e & NOT(:,3) == m)
      listed = listed + 1;
      continue
    end
    k = strfind(t, '.');
    d = max(3, numel(t) - k);
    p = round(str2double(t) * 10^d);
    g = G(e, m, s) * 10^d;
    n = n + 1;
    ok = ok + (p == round(g) || p == floor(g));
  end
end
fclose(fid);

% Section 5.6: subject 2, electrode 5, 100*(DS-EFO-DCN - X)/X, quoted 15.22 44.92 1.46 12.29
q = [15.22 44.92 1.46 12.29];
x = G(5, 1:4, 2); ds = G(5, 5, 2);
pct = 100*(ds - x)./x;
pok = sum(round(q*100) == round(pct*100) | round(q*100) == floor(pct*100));

fprintf('first draws: %.4f %.4f\n', first);
fprintf('Section 5.6 percentages: %.4f %.4f %.4f %.4f (quoted 15.22 44.92 1.46 12.29)\n', pct);
fprintf('Table 4: %d of %d claimed cells reproduced; %d cells not claimed\n', ok, n, listed);
fprintf('%d of %d claimed values reproduced in MATLAB/Octave.\n', ok + pok, n + numel(q));
