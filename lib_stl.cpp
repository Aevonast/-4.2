#include <deque>
using namespace std;

deque<int> dq;

#ifdef __cplusplus
extern "C" {
#endif

    void dobav(int x, int opr) {
        if (opr == 2) {
            dq.push_front(x);
        } else {
            dq.push_back(x);
        }
    }

    void otchist(int x) {
        if (x==1) {
            dq.clear();
        }
        else if(x==2) {
            dq.pop_front();
        }
        else {
            dq.pop_back();
        }
    }

    int kolvo() {
        return (int)dq.size();
    }

    int elem(int idx) {
        if (idx >= 0 && idx < dq.size()) {
            return dq[idx];
        }
        return -1;
    }

    bool pust() {
        return dq.empty();
    }

#ifdef __cplusplus
}
#endif