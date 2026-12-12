%% Force per ampere from the static shift (MATLAB R2023b or newer)
clear; clc; close all;

kflex = input('Stiffness K [N/m] (Enter = 135.5): ');
if isempty(kflex), kflex = 135.5; end
I = input('Current I [A] (Enter = 1): ');
if isempty(I), I = 1; end
b = input('Centre b of the Gaussian [m] (Enter = 0): ');
if isempty(b), b = 0; end

window    = 100;     % samples of the moving standard deviation
threshold = 0.003;   % cm, maximum standard deviation at rest
minDur_ms = 3000;    % ms, minimum duration of a rest interval

[f, p] = uigetfile(fullfile('data', '*.csv'), 'Select the CSV file');
if isequal(f, 0), return; end

txt = readlines(fullfile(p, f));
txt = txt(2:end);
txt = txt(strlength(strtrim(txt)) > 0);
txt = strrep(erase(txt, '"'), ',', '.');
parts = split(txt, ';');
t = str2double(parts(:,1));   % ms
y = str2double(parts(:,2));   % cm
ok = ~isnan(t) & ~isnan(y);
t = t(ok); y = y(ok);

flat   = movstd(y, window) < threshold;
d      = diff([0; flat; 0]);
starts = find(d == 1);
ends   = find(d == -1) - 1;
valid  = (t(ends) - t(starts)) >= minDur_ms;
starts = starts(valid);
ends   = ends(valid);
if numel(starts) < 2
    error('Fewer than two rest intervals found. Adjust threshold or minDur_ms.');
end

n  = numel(starts);
i1 = starts(n-1); f1 = ends(n-1);
i2 = starts(n);   f2 = ends(n);
mean1 = mean(y(i1:f1));
mean2 = mean(y(i2:f2));

x = abs(mean2 - mean1);       % cm
a = (x/100)*kflex/I;          % cm -> m, a in N/A
fprintf('dx = %.5f cm  ->  |f''| = %.4f N/A\n', x, a);

figure;
plot(t, y, 'Color', [0.39 0.58 0.93]); hold on;
yline(mean1, 'g--', sprintf('Mean 1 = %.4f', mean1), 'LineWidth', 1.5);
yline(mean2, 'r--', sprintf('Mean 2 = %.4f', mean2), 'LineWidth', 1.5);
xregion(t(i1), t(f1), 'FaceColor', 'g', 'FaceAlpha', 0.08);
xregion(t(i2), t(f2), 'FaceColor', 'r', 'FaceAlpha', 0.08);
xlabel('Time (ms)'); ylabel('Horizontal position (cm)');
title('Horizontal position'); grid on;
legend('Marker 1', 'Rest position 1', 'Rest position 2', 'Location', 'best');

% Illustrative Gaussian: the width is nominal (the number a*exp(-1/2) read in metres)
c  = a*exp(-1/2);
xg = linspace(b - 4*c, b + 4*c, 1000);
figure;
plot(xg, a*exp(-(xg - b).^2 ./ (2*c^2)), 'LineWidth', 1.8); grid on;
xlabel('x [m]'); ylabel('|f''(x)| [N/A]');
title(sprintf('Gaussian: a = %.4g, b = %.4g, w = %.4g', a, b, c));
