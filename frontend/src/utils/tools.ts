/**
 * 防抖函数
 * @param fn 需要防抖执行的函数
 * @param delay 延迟时间（毫秒）
 */
export function debounce<T extends (...args: any[]) => any>(
  fn: T,
  delay: number
): (...args: Parameters<T>) => void {
  let timer: ReturnType<typeof setTimeout> | null = null;

  // 返回一个新的函数
  return function (this: any, ...args: Parameters<T>) {
    if (timer) {
      clearTimeout(timer);
    }

    timer = setTimeout(() => {
      // 使用 apply 保持 this 指向，并传递参数
      fn.apply(this, args);
    }, delay);
  };
}